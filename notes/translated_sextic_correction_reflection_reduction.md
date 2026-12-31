# Reflected root carrier of the sextic correction

2026-12-19. AI-derived; independent review pending. Uses full_circle_balanced_reflection.md and translated_sextic_carrier_eligibility_correction.md. Restrict to m=864k+3 on translated branch, t=u/v=31/49 mod 128 and mod 27. Denote W=W(E_t), Wref=W(E_-t), g_F=sign(F), E=W g_F (sign correction, not the curve).

The exact full-circle reflection identity is W Wref=sign(F) B2 B3 T, where T=(-1)^# {p>=5:p=3 mod4, v_p(F)>0 even}. Here t is an odd 2-adic unit, so B2=-1; t=1 mod9 gives A=(1-t²)/(1+t²)=0 mod9, hence B3=-1 by the archived conductor table. Thus B2 B3=+1 on the entire selected progression. Therefore
    W Wref=g_F T,
    E=Wref T.
Equivalently the actual correction has a direct elliptic curve representative E_-t apart from the even-inert-depth parity. The symmetric-difference local prime condition of the previous note gives the same relation. At the anchor F=-2*3³*23*83*2060749 all tame exponents are odd, so T=+1 and E=Wref=+1 there. This is a single check, not a frequency estimate. The reflected parameter does not in general lie on the original elliptic orbit.

Horizontal identity for all fixed l:
    E_k E_(k+l)=Wref_k Wref_(k+l) T_k T_(k+l).
If W is eventually negative, E=-g_F eventually and the reflected sign times T must reproduce the exact raw sextic rotation word with the negative absolute phase. Thus merely proving that E is aperiodic (or merely that Wref is aperiodic) is compatible with the hypothesis and cannot settle it. It is enough to show that E has a different rotation response, or lies closer than 1-2c to any periodic predictor.

More precisely, for a periodic +/-1 predictor P, let d_R=limsup fraction(Wref!=P), d_T=limsup fraction(T=-1). The union bound gives limsup fraction(E!=P)<=d_R+d_T. On each residue class of P, g_F takes +1 with frequency 1-2c and -1 with frequency 2c, c~.39806634354. Thus either sign of P*g_F has density >=1-2c, and
    liminf fraction(W=+1) >= max(0,1-2c-d_R-d_T).
Same for W=-1. Any d_R+d_T<1-2c~.2038673 suffices. More generally if E itself is approximable arbitrarily well by periodic signs in upper-density error then both W signs have lower density >=1-2c. No such approximation is established.

The even-depth tail T is a square-divisor problem, distinct from the original eligible-prime parity; the full-circle Greaves theorem cited in the reflection note controls it in height averages, not the thin elliptic orbit. No transfer of that estimate to the orbit or bound on reflected signs is claimed. Aperiodicity of raw sextic and octic is established, whereas the independent reflected-sign criterion remains open. Independent review pending.
