import os
from fractions import Fraction
from pathlib import Path
import struct
import subprocess
import pytest
import trapdoor_framework as tf
from helpers.backend_cases import backend_module, xor_case, check_members


def u64(value):
    return struct.pack('>Q', value)


def blob(value):
    return u64(len(value)) + value


@pytest.fixture
def executable():
    configured = os.environ.get('TRAPDOOR_RIBBON_BRIDGE')
    path = Path(configured or 'build/native/ribbon_bridge').resolve()
    if configured is None and not path.exists():
        pytest.skip('native helper unavailable; build framework/native to enable')
    assert path.is_file(), 'configured native helper must exist'
    return path


def request(executable, mode, data):
    return subprocess.run([str(executable), mode], input=data, capture_output=True)


def test_native_ribbon_all_members_nonmembers_and_evidence(executable):
    fn, books, out = xor_case()
    built = backend_module().RibbonBackend(executable).build(fn, books, out)
    check_members(built, out)
    assert len(built.artifact.apply((b'z', b'zz'))) == 4
    assert built.artifact.apply((b'z', b'zz')) == built.artifact.apply((b'z', b'zz'))
    assert built.artifact.output_port.form is tf.PortForm.TOKEN
    assert built.recovery is None
    assert all(item.kind is tf.EvidenceKind.EXACT for item in built.artifact.evidence)
    with pytest.raises(ValueError):
        built.artifact.apply((b'z',))


def test_ribbon_width_rejected_before_native_invocation():
    fn, books, out = xor_case(16)
    with pytest.raises(ValueError):
        backend_module().RibbonBackend(Path('/does/not/exist')).build(fn, books, out)


def test_ribbon_cap_before_native_invocation():
    fn, books, out = xor_case()
    with pytest.raises(ValueError):
        backend_module().RibbonBackend(Path('/does/not/exist'), max_rows=8).build(fn, books, out)


def test_ribbon_constant(executable):
    bit = tf.FiniteType('bit', 1)
    out = tf.Codebook(tf.Space(bit, 4), ((b'1234',),))
    built = backend_module().RibbonBackend(executable, max_rows=1).build(tf.FiniteFunction('constant', (), bit, (0,)), (), out)
    assert built.artifact.apply(()) == b'1234'


@pytest.mark.parametrize('data', [b'', b'BAD!', b'TFR1', b'TFR1' + u64(1), b'TFR1' + u64(0), b'TFR1' + u64(2**64-1), b'TFR1' + u64(1) + blob(b'key') + blob(b'x'), b'TFR1' + u64(1) + blob(b'key') + blob(b'1234') + b'extra', b'TFR1' + u64(2) + (blob(b'key') + blob(b'1234')) * 2])
def test_native_rejects_malformed_truncated_trailing_duplicate_build(executable, data):
    result = request(executable, 'build', data)
    assert result.returncode != 0
    assert result.stderr
    assert result.stdout == b''


def test_native_binary_build_apply_and_reject_trailing_apply(executable):
    built = request(executable, 'build', b'TFR1' + u64(2) + blob(b'key\x00a') + blob(b'\x00\x00\x00\x02') + blob(b'key\x00b') + blob(bytes(4)))
    assert built.returncode == 0, built.stderr
    # Build response is a single length-delimited native artifact.
    assert built.stdout[:4] == b'TFR1'
    size = struct.unpack('>Q', built.stdout[4:12])[0]
    assert len(built.stdout) == 12 + size
    data = built.stdout + u64(2) + blob(b'key\x00a') + blob(b'key\x00b')
    applied = request(executable, 'apply', data)
    assert applied.returncode == 0, applied.stderr
    assert applied.stdout == b'TFR1' + u64(2) + blob(b'\x00\x00\x00\x02') + blob(bytes(4))
    assert request(executable, 'apply', data + b'extra').returncode != 0
    assert request(executable, 'apply', data[:-1]).returncode != 0
    assert request(executable, 'apply', b'TFR1' + blob(b'bad') + u64(0)).returncode != 0


@pytest.mark.parametrize('mutation', ['width', 'rows', 'count', 'empty_solution', 'trailing_artifact'])
def test_native_rejects_inconsistent_pinned_artifact_layout(executable, mutation):
    built = request(executable, 'build', b'TFR1' + u64(1) + blob(b'key') + blob(b'1234'))
    assert built.returncode == 0, built.stderr
    serialized = bytearray(built.stdout[12:])
    if mutation == 'width':
        struct.pack_into('<I', serialized, 0, 64)
    elif mutation == 'rows':
        struct.pack_into('<Q', serialized, 12, 2**64 - 1)
    elif mutation == 'count':
        struct.pack_into('<Q', serialized, 28, 1)
    elif mutation == 'empty_solution':
        serialized = serialized[:36]
        struct.pack_into('<Q', serialized, 28, 0)
    else:
        serialized += b'extra'
    result = request(executable, 'apply', b'TFR1' + blob(serialized) + u64(1) + blob(b'key'))
    assert result.returncode != 0
    assert result.stderr
    assert result.stdout == b''


def test_native_empty_batch_and_bad_modes(executable):
    built = request(executable, 'build', b'TFR1' + u64(1) + blob(b'key') + blob(b'1234'))
    assert built.returncode == 0, built.stderr
    assert request(executable, 'apply', built.stdout + u64(0)).stdout == b'TFR1' + u64(0)
    assert request(executable, 'unknown', b'').returncode != 0
    assert subprocess.run([str(executable)], input=b'', capture_output=True).returncode != 0


def test_ribbon_physical_span_and_larger_member_set(executable):
    module = backend_module()
    domain = tf.FiniteType('byte', 256)
    out_type = tf.FiniteType('four', 4)
    fn = tf.FiniteFunction.from_callable('mod4', (domain,), out_type, lambda x: x % 4)
    inputs = tf.Codebook(tf.Space(domain, 2), tuple(((i + 256).to_bytes(2, 'big'), i.to_bytes(2, 'big')) for i in range(256)))
    out = tf.Codebook(tf.Space(out_type, 4), tuple((i.to_bytes(4, 'big'),) for i in range(4)))
    artifact = module.RibbonBackend(executable).build(fn, (inputs,), out).artifact
    assert artifact.rank == 2
    assert module.gf2_rank(artifact.stored_words) == 2
    for i in range(256):
        for word in inputs.representations(i):
            assert artifact.apply((word,)) == (i % 4).to_bytes(4, 'big')
    assert artifact.apply_many(()) == ()
    assert module.idealized_output_law(artifact.stored_words, out).decoded_masses == (Fraction(1, 4),) * 4
    with pytest.raises(ValueError):
        artifact.apply((b'x',))
    with pytest.raises(TypeError):
        artifact.apply((bytearray(b'xx'),))


@pytest.mark.parametrize('data', [b'', b'BAD!', b'TFR1' + b'\x00' * 7, b'TFR1' + u64(2**64 - 1)])
def test_python_response_parser_rejects_corruption(data):
    from trapdoor_framework.backends.ribbon import _Reader
    with pytest.raises(RuntimeError):
        _Reader(data).blob()


def test_python_response_parser_rejects_trailing_data():
    from trapdoor_framework.backends.ribbon import _Reader
    reader = _Reader(b'TFR1extra')
    with pytest.raises(RuntimeError):
        reader.finish()


@pytest.mark.parametrize('data', [b'', struct.pack('<IQQQQ', 32, 0, 65, 1, 65)])
def test_python_physical_word_parser_rejects_invalid_native_layout(data):
    from trapdoor_framework.backends.ribbon import _stored_words
    with pytest.raises(RuntimeError):
        _stored_words(data)
