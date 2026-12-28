default(realprecision, 30);

pointkey(Q, p) =
{
    if(Q == [0], return(0));
    return(1 + lift(Q[1]) + p*lift(Q[2]));
};

makebaby(E, P, p, m) =
{
    my(B = Map(), Q = [0]);

    for(j = 0, m-1,
        mapput(B, pointkey(Q,p), j);
        Q = elladd(E,Q,P);
    );

    return(B);
};

accessible(E,U,P,p,d,B,m,G) =
{
    my(V = U, key, b, n);

    if(ellmul(E,U,d) != [0], return(0));

    for(j = 0, d\m,

        key = pointkey(V,p);

        if(mapisdefined(B,key,&b),

            n = j*m+b;

            if(n < d && ellmul(E,P,n) == U,
                return(1);
            );
        );

        V = ellsub(E,V,G);
    );

    return(0);
};

main() =
{
    my(YVALUES = [1000,10000,100000,1000000,10000000]);
    my(INDICES = [2,4,6,8,10,12]);
    my(nk = #INDICES+1);

    my(S = vector(nk));
    my(T = vector(nk));
    my(EC = vector(nk));
    my(AC = vector(nk));
    my(EX = vector(nk));
    my(AP = vector(nk));

    my(prevS = vector(nk));
    my(prevT = vector(nk));

    my(h = x^6-6*x^5-15*x^4+100*x^3-189*x^2+162*x-54);

    my(previousY = 0);
    my(total = 0);
    my(eligible = 0);
    my(found = 0);

    my(Y, roots, candidates, xp, tp, gamma, f, yp);
    my(E,P,U,Np,d,Ip,idx,m,B,G);
    my(FC,FR,ER,w,brute,Q);
    my(L,deltaL,label,ratio,wratio,share);
    my(start = getwalltime());

    print("============================================");
    print("PARI HARMONIC INDEX EXPERIMENT");
    print("============================================");
    print("Initialization: PASS");
    print("Prime bounds = ",YVALUES);
    print("Tracked indices = ",INDICES);

    for(band = 1,#YVALUES,

        Y = YVALUES[band];

        print("Processing band (",previousY,",",Y,"]");

        forprime(p = max(5,previousY+1),Y,

            if(p == 23,next);

            total++;

            if(total % 25000 == 0,
                print("Progress: ",total,
                      ", p=",p,
                      ", seconds=",
                      (getwalltime()-start)/1000.0);
            );

            roots = polrootsmod(h,p);

            if(#roots == 0,next);

            candidates = List();

            for(i = 1,#roots,

                xp = roots[i];
                tp = 1-xp;
                gamma = 2*tp*xp*(2-xp);

                if(kronecker(lift(gamma),p) != 1,next);

                f = xp^3-2*xp^2+2*xp;

                if(kronecker(lift(f),p) == -1,next);

                yp = sqrt(f);

                if(yp^2 != f,
                    error("Square-root failure");
                );

                listput(candidates,[xp,yp]);
            );

            if(#candidates == 0,next);

            eligible++;

            E = ellinit([0,-2,0,2,0],p);

            P = [Mod(1,p),Mod(1,p)];

            Np = ellcard(E);

            d = ellorder(E,P,Np);

            if(Np % d != 0,
                error("Invalid reduction order");
            );

            if(ellmul(E,P,d) != [0],
                error("Order verification failed");
            );

            Ip = Np/d;

            idx = nk;

            for(j = 1,#INDICES,
                if(Ip == INDICES[j],idx = j);
            );

            EC[idx] += #candidates;

            EX[idx] += #candidates/(1.0*Ip);

            m = sqrtint(d)+1;

            B = makebaby(E,P,p,m);

            G = ellmul(E,P,m);

            FC = 0;
            FR = 0;
            ER = 0;

            for(i = 1,#candidates,

                U = candidates[i];

                w = if(U[2] == 0,1,2);

                ER += w;

                if(accessible(E,U,P,p,d,B,m,G),

                    FC++;
                    FR += w;
                );
            );

            if(p <= 1000,

                brute = 0;

                Q = [0];

                for(n = 1,d\2,

                    Q = elladd(E,Q,P);

                    if(Q == [0],next);

                    for(i = 1,#candidates,

                        if(Q[1] == candidates[i][1],
                            brute++;
                        );
                    );
                );

                if(brute != FC,
                    error(Str("Brute-force mismatch p=",p));
                );
            );

            AC[idx] += FC;

            S[idx] += FR/(1.0*d);

            T[idx] += ER/(1.0*Np);

            if(FC > 0,
                AP[idx]++;
                found++;
            );
        );

        L = log(log(Y));

        print("");
        print("============================================");
        print("CHECKPOINT Y = ",Y);
        print("============================================");

        print("Primes examined = ",total);
        print("Eligible primes = ",eligible);
        print("Accessible primes = ",found);
        print("Eligible coordinates = ",vecsum(EC));
        print("Accessible coordinates = ",vecsum(AC));
        print("Full harmonic support = ",vecsum(S));
        print("Centered support = ",vecsum(S)-L/2);
        print("Conditional prediction = ",vecsum(T));

        if(Y == 1000,

            if(abs(vecsum(S)-0.23841110656452801534)>10^-12,
                error("Replay Y=1000 failed");
            );

            if(vecsum(AC) != 12 || found != 8,
                error("Count replay Y=1000 failed");
            );

            print("MAGMA REPLAY: PASS");
        );

        if(Y == 10000,

            if(abs(vecsum(S)-0.34821595860830123378)>10^-12,
                error("Replay Y=10000 failed");
            );

            if(vecsum(AC) != 85 || found != 74,
                error("Count replay Y=10000 failed");
            );

            print("MAGMA REPLAY: PASS");
        );

        if(Y == 100000,

            if(abs(vecsum(S)-0.47003741827937231939)>10^-12,
                error("Replay Y=100000 failed");
            );

            if(vecsum(AC) != 737 || found != 642,
                error("Count replay Y=100000 failed");
            );

            print("MAGMA REPLAY: PASS");
        );

        if(Y == 1000000,

            if(abs(vecsum(S)-0.55915962638504187360)>10^-12,
                error("Replay Y=1000000 failed");
            );

            if(vecsum(AC) != 5947 || found != 5123,
                error("Count replay Y=1000000 failed");
            );

            print("MAGMA REPLAY: PASS");
        );

        print("");
        print("INDEX DECOMPOSITION");
        print("Index, eligible, accessible, primes, S, T, share, A, S/T");

        for(j = 1,nk,

            label = if(j == nk,"OTHER",Str(INDICES[j]));

            share = if(vecsum(S)>0,100*S[j]/vecsum(S),0);

            ratio = if(EX[j]>0,AC[j]/EX[j],0);

            wratio = if(T[j]>0,S[j]/T[j],0);

            print(label,", ",
                  EC[j],", ",
                  AC[j],", ",
                  AP[j],", ",
                  S[j],", ",
                  T[j],", ",
                  share,", ",
                  ratio,", ",
                  wratio);
        );

        if(previousY > 0,

            deltaL = L-log(log(previousY));

            print("");
            print("PRIME-BAND SLOPES");
            print("Index, observed slope, predicted slope");

            for(j = 1,nk,

                label = if(j == nk,"OTHER",Str(INDICES[j]));

                print(label,", ",
                      (S[j]-prevS[j])/deltaL,", ",
                      (T[j]-prevT[j])/deltaL);
            );

            print("Total observed slope = ",
                  (vecsum(S)-vecsum(prevS))/deltaL);
        );

        prevS = S;
        prevT = T;
        previousY = Y;

        print("Elapsed seconds = ",
              (getwalltime()-start)/1000.0);

        print("CHECKPOINT COMPLETE");
    );

    print("");
    print("============================================");
    print("FINAL STATUS");
    print("============================================");
    print("Full harmonic support = ",vecsum(S));
    print("ALL VERIFICATIONS PASSED");
    print("COMPUTATION COMPLETE");
};

main();
