#set document(title: "Exact interval tests for semiprime sums",author:"Dom the Developer")
#let navy = rgb("#102a42")
#let teal = rgb("#006961")
#let ice = rgb("#e8f4f1")
#let linec = rgb("#c8d8dc")
#let muted = rgb("#476071")
#set page(width: 210mm,height: 297mm,margin:(left:21mm,right:21mm,top:23mm,bottom:22mm),
header: context [#set text(font:"Inter",size:8pt,weight:"bold",fill:muted)
  SEMIPRIMES   /   RESEARCH NOTE  07 #h(1fr) 16 DECEMBER 2026
  #v(-1pt)#line(length:100%,stroke:0.6pt+linec)],
footer:context [#set text(font:"Inter",size:8pt,fill:muted)
  #line(length:100%,stroke:0.6pt+linec)
  Dom the Developer   /   Exact interval tests for semiprime sums #h(1fr) #counter(page).display("1") #h(2pt) / #h(2pt) #counter(page).final().first()])
#set text(font:"Lato",size:11.55pt,fill:navy,lang:"en")
#set par(leading:0.63em,justify:false,spacing:0.86em)
#show math.equation: set text(size:11.5pt)
#let title(x,y) = [
#text(font:"Inter",size:9pt,weight:"bold",fill:teal,tracking:0.9pt)[#x]
#v(1pt)
#text(font:"Inter",size:24pt,weight:"bold",tracking:-0.5pt)[#y]
#v(3pt)]
#let h(x) = [#v(3pt)#text(font:"Inter",weight:"bold",size:13.2pt,fill:teal)[#x]#v(-2pt)]
#let boxnote(body)=block(width:100%,inset:(x:12pt,y:10pt),radius:4pt,fill:ice,stroke:(left:2.3pt+teal),body)
#let note(body)=block(width:100%)[#set text(size:9.6pt,fill:muted)
#body]
#let gridtab(cols, ..cells)=block(width:100%)[
#set text(size:10pt)
#show table.cell.where(y:0):set text(weight:"bold",fill:white)
#table(columns:cols,align:(i,j)=>if i==0{left}else{right},inset:(x:7pt,y:6pt),
stroke:none,fill:(i,j)=>if j==0{navy}else if calc.odd(j){rgb("#eff4f6")}else{white},..cells)]

#title[01   THE DECISION PROBLEM][Can one cut settle half the sums?]
#boxnote[*Yes, if we pay for the decision.* There is an exact binary comparator for every product of two distinct primes. A separate lattice argument gives an efficient final step once enough correct comparisons are available. Generating the early answers is the unresolved cost.]
#h[Three results with different assumptions]
#gridtab((1fr,1.74fr),[Input or experiment],[Result],
[Product alone],[All 6,169 distinct odd-prime products below 32,768 recovered. The exact method also solved 48 synthetic products of 28 to 64 bits.],
[An interval and a product],[A degree-six polynomial can sometimes settle a range of millions of integers. A proved size condition guarantees a decision.],
[500 correct answers],[For every 2,048-bit product of two distinct odd primes, at most 905 guaranteed intervals remain using dimension 513. Dimension 4,097 reduces this to 62.])
#h[What is being halved?]
Write $N=p q$, $p>q$, and $S=p+q$. If $N$ is even, direct division settles the problem. Otherwise $q>=3$ is odd. A valid $S$ gives
$ p,q = (S plus.minus sqrt(S^2-4N))/2. $
Exactly one sum with two nontrivial positive integer roots exists by unique factorization. Verifying a proposed sum takes polynomial time in $n$, the bit length of $N$.

There are several ways to order the search. We can halve a list of admissible sums, halve the smaller-factor range, or halve an ordered list of intervals that each admit a proof. Their query counts and the cost of each answer differ.
#h[The decision and search problems are equivalent]
An efficient routine answering whether $S>t$ for arbitrary thresholds would give the two primes after $O(n)$ calls by binary search. Conversely the factors immediately answer any comparison. This equivalence applies to exact, uniform polynomial time. Counting comparisons alone cannot prove it.
#note[The measurements, mathematical guarantees and conditional calculations are separated throughout. All experiments used synthetic products. The work draws on Pollard–Strassen block products and small-root lattice methods. See page 8 for references.]

#pagebreak()
#title[02   AN EXACT COMPARATOR][From a sum cut to a product]
#h[The integer boundary]
Put $r=floor(sqrt(N))$. The function $f(x)=x+N/x$ decreases strictly for $0<x<=r$. For $t>=2sqrt(N)$ define
$ m(t)=floor((t-1-floor(sqrt(t^2-4N)))/2). $
Clamp the result to $[0,r]$. For $t<2sqrt(N)$ set $m(t)=r$. Then
$ S>t quad arrow.l.r.double quad q<=m(t). $
Indeed, the smaller real root of $x^2-t x+N=0$ is $alpha=(t-sqrt(t^2-4N))/2$. We require $q<alpha$. The greatest integer strictly below $alpha$ is $ceil(alpha)-1$, which equals the displayed boundary for integer $t$. The strict inequality handles the case $t=S$.

#h[An exact Boolean answer]
Maintain a certified range $L<=q<=U<=r$. A cut below $L$ is false and one at or above $U$ is true. Otherwise form the residue
$ J=product_(L<=a<=m(t), a " odd") a mod N. $
Here $L>=3$. The Jacobi symbol $(J/N)$ is zero if and only if $q<=m(t)$. No term reaches $p$. When $m(t)<q$ no term can be divisible by $q$, and otherwise the product contains $q$ itself. Update the interval using that single bit.
#boxnote[*Shortcut.* For a positive test, $gcd(J,N)=q$ already. For the entire range of odd integers from 3 through $r$, this always happens. One product suffices, but computing it is a substantial operation.]
#h[Batching the factors]
For $C$ consecutive odd entries starting at $A$, form $F(X)=product_(j=0)^(b-1)(X+2j)$ with $b$ a power of two near $sqrt(C)$. Evaluate at $A+2b k$ by a polynomial remainder tree. Align the final full block at the right endpoint. Any overlap duplicates only existing factors and preserves the zero test. All polynomial divisors in the remainder tree are monic.

Fast polynomial arithmetic takes roughly $sqrt(C)$ ring operations up to logarithmic factors. A broad first range has $C$ on the order of $sqrt(N)$, so the main cost still grows exponentially with $n$.
#note[An arbitrary sum interval $[a,b]$ can be tested by combining the answers to $S>a-1$ and $S>b$. A range subproduct by itself needs the certified lower bound on $q$ to avoid false positives from multiples.]

#pagebreak()
#title[03   MEASURED COSTS][Which halvings took the longest?]
#h[Two search orders]
The first order halves $S$ between $2sqrt(N)$ and $floor(N/3)+3$, restricted to $S equiv N+1 mod 4$. The second halves the odd candidates for $q$ from 3 through $floor(sqrt(N))$. Uncached modes reuse polynomials of the same width but compute the product needed for each nontrivial cut.

The indexed modes first locate the earliest block with zero Jacobi symbol. A prefix ending before that block gives a negative answer. A prefix covering it gives a positive answer. Only a cut inside the block requires refining it. The controller receives a Boolean for each query. The index has already located a coarse interval for the answer.

#h[End-to-end median milliseconds]
#gridtab((0.56fr,1fr,1fr,1fr,1fr,0.96fr),[Bits],[Sum],[Factor],[Sum index],[Factor index],[One gcd],
[28],[0.324],[0.229],[0.192],[0.157],[0.118],
[36],[2.599],[2.054],[1.208],[1.160],[0.987],
[44],[14.654],[11.377],[6.783],[6.714],[6.277],
[52],[91.734],[74.626],[46.194],[43.119],[43.650],
[60],[784.619],[647.612],[362.058],[326.421],[355.369],
[64],[4,785.045],[3,271.909],[1,728.686],[1,624.242],[1,684.956])
#note[Eight generated products per size, one timed call per method per product in rotating order, on a shared host. All methods included setup. The one-gcd method computes the full product and reads the divisor. These timings are not competitive with the previous small balanced-sum experiment.]
#h[The cost moves when the coordinate changes]
For sum cuts at 64 bits, the median was 60 decisions. The slowest occurred at cuts 29–31. The middle fifth of cuts used a median 83.3% of the decision time. Early sum thresholds are large and initially correspond to tiny ranges of $q$.

For factor cuts the median was 31 decisions. The first cut was the slowest in all eight cases. The initial fifth used a median 93.5% of decision time. With an index the first call absorbs most of the work.
#boxnote[Reusing the index reduced median 64-bit sum-search time from 4.785 s to 1.729 s. It moved expensive work to the first call. The accompanying chart shows the individual cuts.]

#pagebreak()
#title[04   THE LOCAL THEOREM][Certifying an entire interval]
#h[Construction]
Suppose $3<=L<=U<=floor(sqrt(N))$. For $L=U$, test division directly. Otherwise let $c=floor((L+U)/2)$, $R=U-c$, and choose integers $1<=d<=t<sqrt(N)$. Set $m=t+1$ and $D=2^t t!$. For $0<=j<=t$ put
$ G_j(X)=N^max(d-j,0)/(2^j j!) product_(i=0)^(j-1) (X-(2i+1)N). $
At $X=q$ the product divided by $2^j j!$ equals
$ q^j / (j!) product_(i=0)^(j-1) ((1-p)/2-i p). $
Since $p>t$, each prime power $v<=j$ is coprime to $p$. The progression contains at least $floor(j/v)$ multiples of $v$. Summing those counts for powers of each prime proves divisibility by $j!$. The prefactor involving $N$ supplies enough further powers of $q$ to give $q^d divides G_j(q)$.

#h[The verifiable certificate]
Use the coefficient rows of $D G_j(c+R Z)$ as an integer lattice. Any nonzero lattice vector $v$ gives a polynomial $P(X)=D sum_j a_j G_j(X)$ with integer weights $a_j$. If
$ m norm(v)^2 < D^2 L^(2d), $
then a true $q$ in the interval satisfies $|P(q)|<=sqrt(m) norm(v)<D L^d$ by Cauchy–Schwarz, since $|(q-c)/R|<=1$. But $D q^d$ divides $P(q)$. Therefore $P(q)=0$. Isolate all integer roots in the interval and check divisibility into $N$. An empty list of verified divisors certifies absence. A failed norm test is inconclusive.

#h[When a short vector is guaranteed]
Let $T=t(t+1)/2$ and $B_t=(product_(j=1)^t j!)^(1/T)$. The coefficient matrix is triangular, with determinant in absolute value
$ Delta=D^m (R/2)^T N^(d(d+1)/2) / B_t^T. $
The standard LLL bound gives $norm(v)<=2^(t/4) Delta^(1/m)$. Substitution proves the sufficient condition
#boxnote[$ R < sqrt(2) m^(-1/t) B_t L^(2d/t) N^(-d(d+1)/(t m)). $]
#note[LLL and exact univariate root isolation run in polynomial bit time for these polynomial-size inputs when $t$ is polynomial in $n$. This is a local statement. It gives no shortcut to determine which interval contains the divisor.]

#pagebreak()
#title[05   CERTIFICATE CHECKS][What the local test resolved]
#h[Direct comparison against two simpler bases]
We generated 40 products, eight each at 32, 48, 64, 80 and 96 bits. For degrees 4 and 6 we tested seven relative widths. At each width we used one interval containing $q$ and one missing it. The known factors positioned these intervals. Only $N$, the endpoints and the method settings were given to the local test.
#gridtab((1.32fr,0.95fr,0.7fr,0.74fr,0.94fr,1fr),[Basis],[Guaranteed],[Hit],[Empty],[Unknown],[Decisive],
[Monomials],[320],[209],[192],[719],[401],
[Odd factors],[480],[289],[278],[553],[567],
[Odd and factorial],[628],[374],[370],[376],[*744*])
The first basis uses $N^max(d-j,0) X^j$. The odd basis uses the shifted product on page 4 divided by $2^j$. The final one also divides by $j!$. All used $d=t/2$. The guaranteed radius improves by the factor $2B_t$ relative to monomials, about 3.52 at degree 4 and 4.50 at degree 6.

#boxnote[*All 1,712 decisive certificates passed independent verification.* The verifier reconstructed the integer combinations and checked the strict norm bounds and roots using exact arithmetic. The largest successful enhanced interval spanned 8,251,137 integers.]
#h[Actual recovery without supplied endpoints]
We then combined the smaller-factor index with a degree-six finish. After each cut, if the remaining interval met the lattice bound, we used the polynomial to recover the answer and skipped all remaining cuts. Otherwise we continued halving.
#gridtab((0.7fr,1fr,1.35fr,1.42fr,1.14fr),[Bits],[Cuts],[Odd slots left],[Local test (ms)],[Total (ms)],
[28],[6],[106],[0.280],[0.480],
[36],[9],[222],[0.339],[1.553],
[44],[11],[857],[0.555],[7.693],
[52],[13],[3,135.5],[0.685],[46.364],
[60],[15],[12,047],[1.212],[298.407],
[64],[17],[13,328],[0.965],[1,313.572])
#note[Each column gives its own median across eight inputs. This was a separate timing run. The combined method recovered all 48 products. It also recovered all 6,169 small products, using a polynomial certificate in 3,633 cases and reaching a singleton in the rest.]

#pagebreak()
#title[06   ALL FACTOR RATIOS][A compact list of certified intervals]
#h[How to cover the whole range]
Take even or odd $n>=64$ and choose $t>=512$ with $t^2<2^(n-1)$. First cover 3 through 31 by singletons. For $j=5,...,ceil(n/2)-1$, divide $[2^j,2^(j+1))$ into 32 equal, half-open integer bands. In band $k=0,...,31$ set $z=j+k/32$. Its left endpoint is $2^j(1+k/32)>=2^z$ by concavity of the logarithm. Clip to $floor(sqrt(N))$ when actually testing.

Select $d$ from $1,...,t$ to maximize the exponent
$ E=2d z/t - (n d(d+1))/(t(t+1)). $
The difference between successive choices identifies $d=floor(z(t+1)/n)$ clamped to $[1,t]$, allowing ties. This choice works even when the prime widths differ substantially.

#h[A conservative constant]
The integral estimate $log(j!)>=j log j-j+1$ uses natural logarithms. The trapezoid bound for the convex function $x log x$ gives
$ sum_(j=1)^t j log j >= T log t-t^2/4. $
Combining yields $log B_t >= log t-3/2$. For $t>=512$ we have $sqrt(2) (t+1)^(-1/t) exp(-3/2)>0.31$. For instance $(t+1)^(1/t)$ decreases and $513^(1/512)<1.013$, while $exp(3/2)<4.49$.

#h[Exact rounding and lookup]
Round $E$ down to a multiple of $1/256$, writing the result $a+h/256$ with $0<=h<256$. Use
$ R_0=floor((31t)/100 dot 2^a dot floor(2^(64+h/256))/2^64). $
The inner floor uses eight successive integer square roots of $2^(64 dot 256+h)$. Page 4 guarantees every subinterval of length at most $2R_0+1$ in this band. If $R_0=0$, use singletons.
#boxnote[*No list of all cells is stored.* A band of length $W$ contributes $ceil(W/(2R_0+1))$ cells. Record the counts and widths. A cumulative count and one multiplication recover any cell by rank, using only $O(n)$ band records.]
#note[For $B<=floor(sqrt(N))$, the comparison $q<=B$ is exactly $B S>=N+B^2$. Above that boundary it is automatically true. This allows a split by cell count to be phrased entirely as a sum comparison.]

#pagebreak()
#title[07   THE 500-ANSWER BOUND][What 500 correct answers buy]
After $k$ correct adaptive comparisons, bisection leaves at most $ceil(C/2^k)$ consecutive cells among the $C$ covered on page 6. Test each of these by the local theorem, clipping endpoints and ignoring empty cells. The true cell yields $q$ and thus $p$ and $S$.

#h[All 2,048-bit products of distinct odd primes]
#gridtab((1.2fr,1fr,1fr,1.35fr),[Dimension],[log₂ cells],[Cuts to one],[Max after 500],
[513],[509.821],[510],[905],
[1,025],[508.323],[509],[321],
[2,049],[507.073],[508],[135],
[4,097],[505.949],[506],[62],
[16,385],[503.855],[504],[15],
[65,537],[501.832],[502],[4],
[262,145],[499.826],[500],[1],
[524,289],[498.825],[499],[1])
#note[Exact integers determine both right-hand columns. Only the displayed logarithms are rounded. Dimension means the number of lattice rows and columns. Even a single high-dimensional reduction can be prohibitively expensive.]
#h[Checking the partition on 82 synthetic products]
We used the known factors to supply threshold answers. For all 82 products, the final cell range contained the true smaller prime. At dimensions 513, 4,097 and 262,145 respectively, the observed remaining counts were 904–905, 61–62 and 1. We performed no large lattice reductions. The 82 rows include 66 pairings of 12 primes and 16 independent products.

#h[How this scales]
For $t$ polynomial in $n$ with $t>=n/4$, the choice on page 6 gives $E=j^2/n+O(1)$ uniformly. This follows by completing the square in $d$ and rounding the maximizer by at most one. Cell widths are therefore $Theta(t dot 2^(j^2/n))$. Up to $O(n)$ endpoint roundings, summing band counts gives
$ C = Theta(2^(n/4) sqrt(n) / t), quad j-j^2/n=n/4-(n/2-j)^2/n. $
The sum of the resulting half-Gaussian weights is of order $sqrt(n)$ by integral comparison. For $t=n$, the computed cuts to one cell are 508, 1,019, 2,043 and 4,090 at 2,048, 4,096, 8,192 and 16,384 bits.
#boxnote[A polynomial increase in dimension saves logarithmically many comparisons. Without a fast source of answers the global cost remains exponential for this design.]

#pagebreak()
#title[08   ANOTHER EXACT FORM][A single coefficient can reveal a prime]
#h[The first change in an alternating sum]
For integers $1<=u<=floor(sqrt(N))$, put
$ F(u)=sum_(j=0)^u (-1)^j binom(N,j)=(-1)^u binom(N-1,u) quad (mod N). $
The second equality is Pascal’s identity summed with alternating signs. Modulo $p$, the polynomial $(1-X)^N$ is $(1-X^p)^q$, so the prefix sum is 1 since $u<p$. Modulo $q$, it is $(1-X^q)^p$. When $u<q$ only the constant term contributes. When $q<=u<2q$ the first two contributions sum to $1-p$. Since $1-p equiv 1 mod p$, the Chinese remainder theorem gives
#boxnote[$ F(u) equiv cases(1 & "if " u<q, 1-p & "if " q<=u<2q) quad (mod N). $]
If $p<4q$, take $u=floor(sqrt(N))$. The least nonnegative residue of $1-F(u)$ is exactly $p$. For arbitrary ratios, start at one and double $u$, clipping to $floor(sqrt(N))$. The first crossing satisfies $q<=u<2q$, so the first deviation from 1 gives $p$. The formula costs at most $1+ceil(log_2 floor(sqrt(N)))$ coefficient queries.

#h[A useful failure case]
For $N=115=23 dot 5$, taking $u=10$ gives $F(u)=1$ modulo 115 despite $u>=5$. The clipped doubling schedule visits 1, 2, 4 and 8, so it succeeds before reaching 10. On all 6,169 small products, the schedule succeeded in at most nine calls. The single terminal coefficient decoded $p$ directly in 2,149 cases.
#h[The computational obstacle]
The binomial index can be exponentially large in $n$. The toy implementation uses exact binomial coefficients and measures correctness only. A uniform polynomial-time method for these modular coefficients would imply polynomial-time factorization via the schedule above. The same issue affects the interval comparator.
#h[References and reproducibility]
#note[Edgar Costa and David Harvey, #link("https://arxiv.org/pdf/1201.2116")[#underline[Faster deterministic integer factorization]], §1, describe block multiplication and fast multipoint evaluation. David Harvey and Markus Hittmeir, #link("https://arxiv.org/pdf/2202.12401")[#underline[A deterministic algorithm for finding $r$-power divisors]], §2, give the short-vector and interval framework. The accompanying archive includes proof checks, exact counts, per-cut timings and the input generation and scoring records. No priority claim is made.]
