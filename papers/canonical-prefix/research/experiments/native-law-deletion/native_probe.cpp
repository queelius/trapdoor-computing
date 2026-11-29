// Research-only public-API diagnostic. Native builder and artifact are unchanged.
#include <lapidary/retrieval/ribbon_retrieval.hpp>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <cmath>
using Ribbon = lapidary::ribbon_retrieval<32>;
using Bytes = std::vector<std::byte>;
uint64_t read64() {
    uint64_t v=0;
    for (int i=0;i<8;++i) {int c=std::cin.get(); if(c<0) throw std::runtime_error("truncated input"); v=(v<<8)|uint64_t(c);}
    return v;
}
void write64(uint64_t v) {for(int i=7;i>=0;--i) std::cout.put(char(v>>(8*i)));}
std::string blob() {auto n=read64(); if(n>(1<<24)) throw std::runtime_error("oversized blob"); std::string x(n,'\0');std::cin.read(x.data(),n); if(!std::cin) throw std::runtime_error("truncated blob");return x;}
void writeblob(const Bytes& b) {write64(b.size());std::cout.write(reinterpret_cast<const char*>(b.data()),b.size());}
std::vector<std::string> keys() {auto n=read64(); if(n>1000000)throw std::runtime_error("oversized key count");std::vector<std::string> out;for(size_t i=0;i<n;++i)out.push_back(blob());return out;}
std::pair<size_t,uint64_t> row(std::string_view k,uint64_t seed,size_t rows) {
    uint64_t h=lapidary::membership_fingerprint(k)^seed;
    size_t start=rows>64?(h>>32)%(rows-63):0;
    uint64_t c=h*0xbf58476d1ce4e5b9ULL;c^=c>>31;c|=1;
    return {start,c};
}
void endinput() {if(std::cin.peek()!=EOF)throw std::runtime_error("trailing input");}
int main(int argc,char**argv) {try {
    if(argc!=2)throw std::runtime_error("mode required");
    char magic[4]{};std::cin.read(magic,4);if(std::string(magic,4)!="NLD1")throw std::runtime_error("invalid protocol");
    const std::string mode=argv[1];
    if(mode=="build") {
        auto seed=read64(), epsbits=read64(), cap=read64(), n=read64();double eps=std::bit_cast<double>(epsbits);
        if(!std::isfinite(eps)||eps<0||eps>100||cap>1000||n>1000000)throw std::runtime_error("invalid build options");
        Ribbon::builder b;b.with_seed(seed).with_epsilon(eps).with_max_attempts(cap);
        std::set<std::string> seen;
        for(size_t i=0;i<n;++i){auto k=blob();auto v=read64();if(k.empty()||!seen.insert(k).second||v>UINT32_MAX)throw std::runtime_error("invalid member");b.add(k,v);}
        endinput();auto built=b.build();std::cout.write("NLD1",4);
        write64(built.has_value());
        size_t attempts=0;
        if(built){std::mt19937_64 rng(seed);for(attempts=1;attempts<=cap;++attempts)if(rng()==built->seed())break;if(attempts>cap)throw std::runtime_error("seed recovery failed");}
        else attempts=n?cap:0;
        write64(attempts);if(built)writeblob(built->serialize());
    } else if(mode=="rows") {
        auto requested=read64(), rows=read64();if(rows<64||rows>1000000)throw std::runtime_error("invalid rows");auto ks=keys();endinput();std::mt19937_64 rng(requested);auto seed=rng();
        std::cout.write("NLD1",4);write64(seed);write64(ks.size());for(auto&k:ks){auto[s,c]=row(k,seed,rows);write64(s);write64(c);}
    } else if(mode=="diagnose") {
        auto raw=blob();Bytes bytes(raw.size());std::memcpy(bytes.data(),raw.data(),raw.size());
        lapidary::phf_serial::reader reader(bytes);uint32_t width;uint64_t seed,rows,n,count;
        if(!reader.read(width)||!reader.read(seed)||!reader.read(rows)||!reader.read(n)||!reader.read(count)||width!=32||rows<64||rows>1000000||n==0||rows<n||count!=rows||reader.remaining()!=4*count)throw std::runtime_error("invalid artifact layout");
        std::vector<uint32_t> words(count);for(auto&w:words)if(!reader.read(w))throw std::runtime_error("truncated words");
        auto native=Ribbon::deserialize(bytes);if(!native)throw std::runtime_error("deserialize failed");
        auto individual=read64();if(individual>1)throw std::runtime_error("invalid detail flag");auto ks=keys();endinput();
        std::vector<std::map<uint32_t,uint64_t>> counts(rows-63);std::vector<uint32_t> outputs;
        for(auto&k:ks){auto[s,c]=row(k,seed,rows);uint32_t y=0;while(c){auto bit=std::countr_zero(c);y^=words[s+bit];c&=c-1;}if(y!=native->lookup(k))throw std::runtime_error("diagnostic XOR disagrees with native lookup");++counts[s][y];if(individual)outputs.push_back(y);}
        std::cout.write("NLD1",4);write64(ks.size());write64(counts.size());for(auto&m:counts){write64(m.size());for(auto[v,c]:m){write64(v);write64(c);}}write64(outputs.size());for(auto y:outputs)write64(y);
    } else throw std::runtime_error("unknown mode");
    return 0;
} catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 1;}}
