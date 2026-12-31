// PR93 section 35. Exact signed-target certificate, GMP C++17.
// Inputs: the residual envelope and unique root hex files produced in sections 31 and 34.
// g++ -O3 pr93_signed_target.cpp -lgmpxx -lgmp -o signed_target
#include <gmpxx.h>
#include <iostream>
#include <fstream>
#include <string>
#include <cassert>
using Z=mpz_class; Z C;
Z mod(Z a){mpz_mod(a.get_mpz_t(),a.get_mpz_t(),C.get_mpz_t());return a;}
Z gcd(Z a,Z b){Z g;mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return g;}
Z inv(Z a){Z x;assert(mpz_invert(x.get_mpz_t(),a.get_mpz_t(),C.get_mpz_t()));return x;}
struct D{Z v,d; D(Z v_=0,Z d_=0):v(mod(v_)),d(mod(d_)){} };
D operator+(D a,D b){return D(a.v+b.v,a.d+b.d);}
D operator-(D a,D b){return D(a.v-b.v,a.d-b.d);}
D operator*(D a,D b){return D(a.v*b.v,a.d*b.v+a.v*b.d);}
D sq(D a){return D(a.v*a.v,2*a.v*a.d);}
using Pair=std::pair<D,D>;
Pair dbl(Pair a){D x=a.first,z=a.second,xx=sq(x),zz=sq(z),xz=x*z;return {sq(xx-D(2)*zz),D(4)*xz*(xx-D(2)*xz+D(2)*zz)};}
Pair add(Pair a,Pair b,D base){D x=a.first,z=a.second,y=b.first,w=b.second;return {sq(x*y-D(2)*z*w),base*sq(x*w-y*z)};}
Pair lad(unsigned long k,D base){Pair a={D(1),D(0)},b={base,D(1)};for(int i=63-__builtin_clzl(k);i>=0;--i){Pair s=add(a,b,base);if((k>>i)&1){a=s;b=dbl(b);}else{a=dbl(a);b=s;}}return a;}
D affine(Pair a){Z z=inv(a.second.v),x=mod(a.first.v*z);return D(x,(a.first.d-x*a.second.d)*z);}
Z f(Z x){return mod(x*(x*x-2*x+2));}
int main(){
    std::string s;std::ifstream e("/tmp/primary_envelope.hex");e>>s;assert(C.set_str(s,16)==0);
    std::ifstream a("/tmp/unique_root.hex");a>>s;s=s.substr(0,s.find('\\'));Z x;assert(x.set_str(s,16)==0);
    assert(gcd(f(x),C)==1);D bx=affine(lad(489,D(1,1)));Z by=mod(bx.d*inv(489));assert(mod(by*by-f(bx.v))==0);
    std::cout<<"oriented 489P PASS"<<std::endl;
    D ax=affine(lad(163,D(x,1)));assert(ax.v==bx.v);assert(gcd(ax.d,C)==1);Z y=mod(163*by*inv(ax.d));
    assert(mod(y*y-f(x))==0);assert(mod(y*ax.d-163*by)==0);std::cout<<"signed target PASS"<<std::endl;
    Z b=mod(Z(49)*inv(9)),c=mod(-Z(287)*inv(27));assert(gcd(x-b,C)==1);
    Z l=mod((y+c)*inv(x-b)),rx=mod(l*l+2-x-b),ry=mod(l*(x-rx)-y);
    assert(mod(ry*ry-f(rx))==0);assert(gcd(f(rx),C)==1);
    Pair R=lad(163,D(rx));assert(R.second.v==0&&gcd(R.first.v,C)==1);std::cout<<"exact order 163 at every prime PASS"<<std::endl;
    std::ofstream out("/tmp/pr93_signed_target.hex");out<<x.get_str(16)<<"\n"<<y.get_str(16)<<"\n"<<rx.get_str(16)<<"\n"<<ry.get_str(16)<<"\n";
}
