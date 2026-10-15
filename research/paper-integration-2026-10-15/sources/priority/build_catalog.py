from pathlib import Path
import hashlib,json
R=Path('/home/spinoza/.codex/worktrees/9c46/trapdoor-computing-oai')
B=R/'research/paper-integration-2026-10-15'; S=B/'sources/priority'
def file(p):
 p=Path(p);p=p if p.is_absolute() else R/p
 return dict(repository_path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def local(n):return file(S/n)
def inherited(p):return file('research/'+p)
cat={
 'schema_version':1,'date':'2026-10-15','requested_baseline':'08e6a7b','branch':'codex/finite-trapdoor-framework',
 'scope':'Single targeted priority check for integrated explicit-prefix-tree P/NP-complete contrast; at most three new primary leads; no experiments or family expansion.',
 'conclusion':{'combined_equivalent_theorem_located':False,'historical_priority':'unresolved; search absence and access failures supply no novelty evidence',
 'closest_precise_antecedent':'AABS Definition 4 and equation (19): sparse forbidden-set grouped feasibility at target 1-2^-k iff linear-classification dimension of ({0},E) is at most D-k, using the existing elementary higher-rank extraction and polynomial trie encoding.',
 'contribution':'Modest representation-sensitive stopped-tree synthesis and grouping complexity boundary; no new avoidance, classification, quadratic-weight, or matroid hardness principle.'},
 'sources':[
 {'id':'aabs2015v3','new_lead':1,'title':'Linear Boolean classification, coding and “the critical problem”','authors':['Emmanuel Abbe','Noga Alon','Afonso S. Bandeira','Colin Sandon'],
 'version':'arXiv:1401.6528v3, 2015-06-27; first submission 2014-01-25',
 'primary_urls':['https://arxiv.org/abs/1401.6528v3','https://arxiv.org/pdf/1401.6528v3','https://doi.org/10.1109/TIT.2016.2531085'],
 'journal_metadata':{'title':'Linear Boolean Classification, Coding and the Critical Problem','journal':'IEEE Transactions on Information Theory','volume':62,'issue':4,'pages':'1667-1673','year':2016,'doi':'10.1109/TIT.2016.2531085','verification':'DOI-specific Crossref record; exact preprint title/authors checked on arXiv record and PDF'},
 'read':['§1 introduction and motivation, pp.1–4','Complete §§2.1–2.4, pp.5–8: Definitions1–5, equations(11)–(23), all surrounding equivalences and random-matrix discussion','§5, p.13, and bibliography pp.13–14'],
 'relevant_statement':{'location':'§2.3 equation(19), p.7; Definition4 and equivalence discussion pp.7–8','formula':'m*(S1,S2)=D-max{dim(V):V intersect (S1+S2) is empty}; S-distinguishable iff ker(M) intersect S is empty','proof_scope':'All relevant accompanying algebra inspected. No separate theorem/proof is deferred for these equivalences: Mx1=Mx2 iff M(x1+x2)=0, then rank-nullity. Lemma1 probabilistic bound in §2.1 defers a proof to source[2]; not treated as read.'},
 'matched_input':'Take explicitly listed S1={0}, S2=E. Matrices and avoiding subspaces are homogeneous over F2. AABS does not specify a general input encoding or algorithmic decision complexity here.',
 'matched_objective':'Minimize parity-query rank equals D minus maximal avoiding dimension. Fixed grouped-target minimum dimension is k on feasible instances, so objectives are not identical; maximum feasible target exponent equals maximal avoiding dimension.',
 'representation_cost':'Explicit-list classes give sumset at most |S1||S2| vectors. E plus zero has a complete sparse trie with O(D(|E|+1)) nodes; rational target has O(k) ordinary binary bits. Costs are this audit’s direct encoding deductions.',
 'implication':'Exact sparse-family feasibility threshold antecedent, after existing higher-rank extraction. No stopped-tree completion or exact probability theorem is stated in inspected sections. §5 leaves probabilistic and efficient classification as future work.',
 'not_read':['§3 detailed annulus extremal proofs (not needed for matched equivalence)','Journal PDF and 2014 conference proof not obtained; bibliographic identities are distinguished'],
 'artifacts':[local('abbe-alon-bandeira-sandon-1401.6528v3.pdf'),local('abbe-alon-bandeira-sandon-1401.6528v3.txt'),local('abbe-arxiv-record.html'),local('abbe-journal-crossref.json'),local('abbe-crossref-query.json')]},
 {'id':'rameshwar-kashyap2022v2','new_lead':2,'title':'Linear Runlength-Limited Subcodes of Reed-Muller Codes and Coding Schemes for Input-Constrained BMS Channels','authors':['V. Arvind Rameshwar','Navin Kashyap'],'year':2022,
 'version':'arXiv:2205.04153v2, 2022-08-04; first submission 2022-05-09; arXiv record says accepted ITW2022, 10 pages',
 'primary_urls':['https://arxiv.org/abs/2205.04153v2','https://arxiv.org/pdf/2205.04153v2'],
 'read':['§II constraint/code model, PDF p.2','§III definitions, equation(2), TheoremIII.2, pp.2–3; other theorem statements only','§IV PropositionIV.1 and its complete proof, PDF p.4'],
 'relevant_statement':{'location':'TheoremIII.2, p.3; PropositionIV.1 and proof, p.4','formula':'Asymptotic maximal linear RLL-subcode rate <=R/(d+1); finite bound dim(RLL subcode)<=K-dt when an information set contains t disjoint consecutive (d+1)-blocks.','proof_scope':'Finite proposition proof read in full: each constrained projected block of a linear code has at most two allowed patterns; the information-set projection counts all codewords. The remainder of the global asymptotic-rate proof and channel sections was not audited.'},
 'matched_input':'A fixed family of ambient RM codes, RLL constraint and coordinate ordering; constraint is finite-state, not a supplied explicit stopped tree.',
 'matched_objective':'Maximize linear-subcode dimension/rate with all words contained in a constrained set. Genuine synthesis antecedent, but no nontrivial prescribed acceptance fraction or minimum seed cost.',
 'representation_cost':'Compact constraint graph/code description can be much smaller than the full word tree. No polynomial tree expansion follows.',
 'implication':'No equivalent combined stopped-tree contrast among inspected statements.',
 'artifacts':[local('rameshwar-kashyap-2205.04153v2.pdf'),local('rameshwar-kashyap-2205.04153v2.txt'),local('rll-arxiv-record.html')]},
 {'id':'shankar2003-access','new_lead':3,'title':'On viewing block codes as finite automata','authors':['Priti Shankar','Amitava Dasgupta','Kaustubh Deshmukh','B. Sundar Rajan'],'year':2003,
 'journal':'Theoretical Computer Science','volume':290,'issue':3,'pages':'1775-1797','doi':'10.1016/S0304-3975(02)00083-X',
 'primary_urls':['https://www.sciencedirect.com/science/article/pii/S030439750200083X','https://www.csa.iisc.ac.in/TR/list.html','https://www.csa.iisc.ac.in/TR/1999/7/'],
 'read':['Institutional report-list entry1999-7 in web tool; DOI-specific Crossref metadata'],
 'access':[{'url':'https://www.csa.iisc.ac.in/TR/1999/7/','tool':'web open/click','status':404},{'url':'https://www.sciencedirect.com/science/article/pii/S030439750200083X','tool':'web open','status':403},{'url':'https://www.csa.iisc.ac.in/TR/list.html','tool':'requests','status':403,'note':'Web tool nevertheless read list entry and actual directory link'}],
 'metadata_note':'Report list gives Dasgupta first; journal Crossref gives Shankar first. Journal citation uses journal order.',
 'implication':'Full relevant theorem/proofs unavailable. No equivalence or non-equivalence conclusion inferred from metadata.',
 'artifacts':[local('shankar-crossref.json')]},
 {'id':'geelen-nelson2015-author','new_lead':False,'title':'The critical number of dense triangle-free binary matroids','authors':['Jim Geelen','Peter Nelson'],
 'version':'Author version dated 2015-05-12; journal2016','journal':'Journal of Combinatorial Theory, Series B','volume':116,'pages':'238-249','year':2016,'doi':'10.1016/j.jctb.2015.08.003',
 'primary_urls':['https://www.math.uwaterloo.ca/~apnelson/trianglethreshold.pdf','https://doi.org/10.1016/j.jctb.2015.08.003'],
 'read':['Introduction pp.1–2 reread; definition, alternate affine-cover formulation, graphic specialization and attribution'],
 'relevant_statement':{'location':'Introduction p.1 first paragraph; p.2 first paragraph','formula':'Critical number is minimum codimension of a flat avoiding E; for graphic M(G), critical number=ceil(log2 chromatic(G)).','proof_scope':'These introductory comparisons are stated without a full graphic proof there. This audit independently checked the kernel/vertex-color equivalence, as in the existing family-A proof; density theorems are not used.'},
 'matched_input':'Explicit nonzero binary point set; if nonspanning, extending by a direct complement preserves minimum avoiding codimension.',
 'matched_objective':'Avoiding-subspace codimension matches AABS classifier rank; minimum grouped-source rank at a fixed target remains a different quantity.',
 'artifacts':[inherited('grouped-labels-2026-10-15/sources/codes/geelen-nelson-critical-2015.pdf'),inherited('grouped-labels-2026-10-15/sources/codes/geelen-nelson-critical-2015.txt'),local('geelen-crossref.json')]},
 {'id':'rameshwar-kashyap2023v4-reused','new_lead':False,'title':'Estimating the Sizes of Binary Error-Correcting Constrained Codes','authors':['V. Arvind Rameshwar','Navin Kashyap'],'year':2023,'version':'arXiv:2301.05098v4, 2023-04-19; PDF draft date2023-04-20',
 'primary_urls':['https://arxiv.org/abs/2301.05098v4','https://arxiv.org/pdf/2301.05098v4'],
 'read':['TheoremIII.1 and complete proof, printed p.8','§IV-A pp.19–23: 2-charge definition, LemmaIV.1 and complete proof, construction discussion and LemmaIV.2'],
 'relevant_statement':{'location':'TheoremIII.1 p.8; §IV-A2 pp.21–23','formula':'N(C;A)/|C|=sum_{s in C-perp} Fourier(1_A)(s); structured dual conditions control constrained counts.','proof_scope':'Plancherel proof fully reread. LemmaIV.1 Fourier proof and subsequent §IV-A2 synthesis discussion read. No reliance on sufficiency details of LemmaIV.2 for an arbitrary given t, and no general inverse theorem inferred.'},
 'matched_input':'Supplied linear code and constrained set; design discussion exploits particular affine/Fourier structure of 2-charge constraints, not arbitrary prescribed explicit prefix trees.',
 'matched_objective':'Both counting and actual design of codes with controlled constrained counts occur. Do not describe as evaluation-only prior work.',
 'representation_cost':'Dual-code enumeration remains exponential in dimension generally; compact state graph cannot automatically be expanded polynomially to a tree.',
 'artifacts':[inherited('grouped-labels-2026-10-15/sources/codes/rameshwar-kashyap-2301.05098.pdf'),inherited('grouped-labels-2026-10-15/sources/codes/rameshwar-kashyap-2301.05098.txt')]},
 {'id':'mceliece1996-reused','new_lead':False,'title':'On the BCJR trellis for linear block codes','authors':['Robert J. McEliece'],'journal':'IEEE Transactions on Information Theory','volume':42,'issue':4,'pages':'1072-1092','year':1996,'doi':'10.1109/18.508834',
 'primary_urls':['https://authors.library.caltech.edu/records/rr13a-7te87','https://doi.org/10.1109/18.508834'],
 'read':['Printed p.1080, equations(4.11),(4.16), Theorem4.6 and complete supplied proof, equations(4.22)–(4.25)'],
 'relevant_statement':{'formula':'Past-projection rank plus future-subcode dimension equals code dimension; equal-size cosets imply common outdegree.','proof_scope':'Rank-nullity argument and coset-counting proof reread, not merely terminology.'},
 'matched_input':'Known full linear code and its trellis, not an unknown code with target stopped masses.',
 'matched_objective':'State/trellis complexity preserves the external code. The stopped synthesis cost optimizes dimension of the unknown external code.',
 'artifacts':[inherited('exploration/sources/prefix/mceliece-bcjr-1996.pdf'),local('mceliece-selected-reading.txt')]},
 {'id':'existing-trellis-audit','new_lead':False,'reading_mode':'Inherited proof-level audit; no claim of fresh proof rereading for Forney/Kashyap',
 'artifacts':[inherited('paper-priority-2026-10-15/trellis.md'),inherited('paper-priority-2026-10-15/trellis-sources.json')],
 'remaining_gaps':['Kschischang–Sorokine1995 full proof inaccessible','Sorokine–Kschischang–Durand1994 only pp.270–271 obtained; remainder of §2 inaccessible','Crapo–Rota1970 original chapter unread'],
 'implication':'No exclusion of an older stopped-tree completion corollary. Standard triangular completion and no-reentry proof remain an exact local derivation, not a verified new general principle.'},
 {'id':'existing-sampling-and-hardness','new_lead':False,'reading_mode':'Existing reports read; primary sampling/hardness proofs inherited, not freshly audited',
 'artifacts':[inherited('grouped-labels-2026-10-15/literature/sampling.md'),inherited('grouped-labels-2026-10-15/literature/sampling-sources.json'),inherited('grouped-labels-2026-10-15/literature/hardness.md'),inherited('grouped-labels-2026-10-15/literature/hardness-sources.json')],
 'implication':'Repeated-label refinements and free DDG design are classical. Original GJS coloring premise was inspected previously. Original Knuth–Yao remains unread.'}
 ],
 'fresh_search_log':[
 {'engine':'web search','query':q} for q in ['binary matroid critical exponent computing NP complete representation graph coloring','linear codes constrained systems largest linear subcode synthesis constraints tree','"partial" "code tree" "linear" completion prefix probabilities','Crapo Rota "critical problem" theorem chapter 16 pdf','"Linear Runlength-Limited Subcodes" pdf Rameshwar Kashyap','"On viewing block codes as finite automata" pdf Shankar']
 ],
 'discovery_only':['Crapo–Rota chapter: search produced later expositions; no new proof investigation','Support-constrained generator matrix optimal-code search result: not selected or read','Matroid homomorphism complexity search result: not selected or read','Kung critical-problem exposition search result: not selected or read'],
 'local_deductions_not_prior_attribution':['Exact probability-to-avoidance bridge from existing family-A proof','E-list and class-list polynomial conversion costs','Sparse trie costs and ordinary binary denominator encoding','Maximum feasible exponent versus minimum classifier-rank objective comparison','Combined explicit-tree contrast is a local theorem package; no novelty inference from absent results'],
 'validation':{'type':'Document/provenance validation only; no new mathematical experiments or test-suite claims','new_lead_count':3,'report':file(B/'priority.md'),'all_listed_existing_artifact_sizes_and_hashes':'Computed from actual files when catalog built','preservation':'Writes limited to priority.md, priority-sources.json and sources/priority/; no commit or remote action'}
}
B.joinpath('priority-sources.json').write_text(json.dumps(cat,indent=2,ensure_ascii=False)+'\n')
print('Wrote catalog:',len(cat['sources']),'source records;',sum(isinstance(s.get('new_lead'),int) and not isinstance(s.get('new_lead'),bool) for s in cat['sources']),'new leads')
