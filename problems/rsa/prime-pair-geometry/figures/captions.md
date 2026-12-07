# Additional figure captions

By Dom the Developer. All graphics are computed plots, using known small pairs or explicit analytic equations. None is a benchmark of unknown-factor recovery.

## equilateral_prime_grid

All 625 ordered pairs of the 25 primes through 97 are shown in an equilateral triangle. With c=17, barycentric coordinates are a=p/(p+q+c), b=q/(p+q+c), and w=c/(p+q+c). The displayed Cartesian coordinates are x=b+w/2 and y=(sqrt(3)/2)w. Point color is N=pq on a logarithmic scale. The blue curve is the continuous contour pq=221, and the red markers use the known ordered pairs (13,17) and (17,13). The affine change from a right triangle to an equilateral triangle changes the display but retains the same point-selection task. The triangle vertices belong to the continuous boundary, not to finite prime inputs.

## normalized_product_parabola

For each product N, the scale c=2sqrt(N) maps its continuous contour to T=(1+D^2)/2, where T=a+b and D=a-b. The pale triangular region is |D|<=T<=1. Markers show the known pairs (3,97), (5,23), (11,11), (37,13), and (97,3). Their products differ, and each uses its own scale. N must be retained alongside the normalized point for reversal. The inverse is p=sqrt(N)(1+D)/(1-D), q=sqrt(N)(1-D)/(1+D). The normalized curve is known; selecting the prime-producing D remains unresolved.

## product_rings_3d

All 225 ordered pairs of primes through 47 are placed at X=r(p^2-q^2)/(p^2+q^2), Y=2rpq/(p^2+q^2), and z=log2(N+1), with r=N/(N+289). Curves at N=15,77,221,481,1763 illustrate constant-product semicircles at their corresponding heights. The translucent surface is the analytic lift z=log2(1+289r/(1-r)). Height is determined completely by N, and therefore by the radius; it supplies no independent constraint on the angular position. The surface is a visualization, not a new factoring mechanism.

## radius_sensitivity_precision

Left: for the original disk map with adaptive scale s=sqrt(N), write sigma=(p+q)/(2sqrt(N)). Then Z=R^2=1-4/(sigma+1)^2. The marked ratios p/q=2,4,9,25 determine their sigma values exactly through sigma=(sqrt(rho)+1/sqrt(rho))/2. The shaded range Z<=1/2 is used in the sufficient precision statement on the right.

Right: assuming a certified uncertainty interval with 1-Z>=1/2, the derivative dS/dZ=2sqrt(N)/(1-Z)^(3/2) bounds propagated error in S. For n-bit N, a squared-radius error at most 2^(-b), with b=ceil(n/2)+4, contributes strictly less than 1/2 to the error in S. Other arithmetic error must be controlled within the remaining margin. The plot uses n=32,64,128,256,512,1024,2048 and displays b=20,36,68,132,260,516,1028. This is a sufficient analytic precision budget, not a claim that the correct radius has been computed, and not timing or factorization-success data.

## radius_angle_coordinates

All 625 ordered pairs of primes through 97 are shown with horizontal coordinate theta=2arctan(q/p), in degrees, and vertical coordinate r=N/(N+289). Color is the product N on a logarithmic scale. The product N=221 specifies the entire horizontal line r=13/30. Red markers identify the two known prime-pair angles. The vertical symmetry line theta=90 degrees represents equal factors; exchanging p and q reflects theta to 180 degrees minus theta. Unwrapping the disk makes explicit that a known product fixes a radius while the selected prime angle still requires computation.

## Reproduction

Run `python code/make_new_figures.py` from the project directory. Each figure is emitted as a high-resolution PNG and a vector PDF. Required libraries: NumPy and Matplotlib.
