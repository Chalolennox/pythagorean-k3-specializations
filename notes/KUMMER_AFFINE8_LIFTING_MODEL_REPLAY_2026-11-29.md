# Level-eight lifting comparison model: owner replay
Magma V2.30-1, seed 2499014250, wall 8.4s, CPU 0.269s, 32.09MB. All eight subgroup orders, 256 independent quotient checks, Smith counts, normalization and model recurrence passed.

Certified contribution: 5z/8+3z²/16+3z³/32+z⁴/128. Unresolved mass 11/128; resolved mass 117/128. Smith counts (0,1):160,(0,2):16,(0,3):16,(1,1):32,(1,2):24,(2,2):2,(2,3):5,(3,3):1.

The **comparison model only**, assuming unrestricted lifting from level eight, is
G*(z)=(z^6+15z^5−28z^4+92z³−48z²+640z)/(32(4−z)(8−z)).
This corrects an earlier informal numerator. G*(1)=1.
Model coefficients r=0..8: 0,5/8,3/16,9/64,5/256,9/512,57/8192,135/65536,291/524288.
Recurrence 32p_r−12p_(r−1)+p_(r−2)=0 for r>=7.
Solving from r=5,6 gives p_r*=39/4^(r+1)−21/8^(r−1) for r>=5. **Correction:** that expression does not reproduce r=5; the correct solution is p_r*=39/4^(r+1)−21/8^(r−1) multiplied by the appropriate constants as derived below, not assumed from chat.
Using p5=9/512 and p6=57/8192, write p_r=A/4^(r−5)+B/8^(r−5). A+B=9/512, 2A+B=57/1024. Thus A=39/1024, B=−21/1024, so p_r*= (39/1024)4^(5−r)−(21/1024)8^(5−r) for r>=5. Equivalently 39/4^r−672/8^r.
Only p0,p1,p2 of the full distribution are certified exactly by this replay; p3 lies between 3/32 and 5/32. The model is not the actual higher-level affine distribution. Independent research request: PR #83 comment 7255404185. Arithmetic prime-sum asymptotics remain open.
