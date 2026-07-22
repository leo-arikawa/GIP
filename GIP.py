# GIP - Genomic Interactive Plotting
# Standalone distribution: GO and KEGG engines are embedded below.
# No external bp_go.py or kegg.py file is required.

"""Lançador unificado para as redes KEGG e GO Terms.

Os códigos científicos originais não são alterados. Este arquivo somente coleta
as opções do usuário, carrega o módulo escolhido e chama o seu main().
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import os
from pathlib import Path
import sys
import textwrap
import tkinter as tk
import types
from tkinter import colorchooser, filedialog, messagebox, ttk


CODIGOS = {}

# Na versão standalone (GIP.py), este dicionário recebe os dois códigos
# originais completos. None mantém compatibilidade com os arquivos externos.
CODIGOS_INCORPORADOS = {
    "GO Terms": __import__("zlib").decompress(__import__("base64").b85decode("c-rMXO>f*tcK7}j75cEGMYURO%j=Pb3&^&tb;e@}mS%P`od&@stGg+&Ne;=DyX`Ts$T61yyNeux0GmyK>}gMn067G?%s-hwko<(a_o_%%k?fYVGjoazsoC}M>eZ`Puih8S57;bmgUp-t(>444*S}+@XNS+unVIo`GaiJ+cYnCy5!+!CFU!1~@ddl`Vjg)c=c$)@foJs|uw90Iy!Xq9rCwe@2cG-OEU{}47US%c$2@1IAI9%JwMsy!1~~iT^6fEu`ReqGx5qZiz32wY%i$J0E;uuv7g@A(zDFOI6#$k-Nx}SN0lyh@Sh{=TMN4SD8zr;-0pj2%QIf%A*gVO?_eorMfb3%8g{y>_JTJm1Vd27?0UkpE_aq3v`{Q^2mN1}5!B<7XQULz^_|;d(?DMl1$FC3B3G*hIpjVO|u@gWMhxe1%kCq{nT+G91u~U}E$&JUNFrItRHutfm7yCfej0QYLLKI$Rv&Awh!kkB(5U^Ri3}!&Vr+dS_$9qp~<}C{-UB*GO2Md-+VrA@Il3nMi=ks1KTmZHOyULRo;CaQ|W=U=XYU#SHgHohh6i$E%h=M@xG%C940RW#)xnJbeh<CIh3RCq$Jocs;tVp|s?D{&4xtCq=87*z_94i-I+5vf%g+ZQjA7PizWwV$UIO`SG#jC1xxd6V#q6%K>#epZV4|+)N>W9(LdzY}rEDil@4mg^{b%?8GDeZbiwm$4J_>mxG8-!V0Qw7bqES9Zk*8V(6a-LBm_wqCM>@!&X%WTPeeC6}BU?=nuCh?)(=A{?qu$%#(GIw$97T0c;B!y{7M5e%0g=~GuGF~jRn7v72PSq8{_=EibU~%2Qyf&>P`rdyR7IP2-?@X&|hn-~Q!u5(G3n$Bh=cch+B<Ui_3&Upnb@LYfC<^j=RDlx0>vcA7wj|_fzFvOq67kG14vWx>9OJ=&egK0aEF$h0u#J*v4#b9yZ%CrZiE893sYP{RPNURArx~o6X?*`r|MEZo`455}Bqy*i4#GT5;_v>1@~~oyzF~DD-l969?#}rNDWBkj8z)|r&b@L{H5}JwP=7-Lq-L2ukU>y^{yHVVk_7bE2BK%MjU1exr7d|s0O^(`YqNzg4tC3$)V$D!a<_%omlNe^y_(80f&>Nmm3{Z;Vi_gnLK=qg90at-7D)i&8s$4}QWB3KM|uATh}=Fv|54cGgrt9cN^ItsqZX@VJcqf!=pPL1Y#dV6$DZJ$B$fL$Nh1!x%zAa9u1~Zx>918W9@X5saks1;_Mh=&!2z0SJQ)mDk6^=D0;MpXCIY9|-UJYW#x_kGmJnxoSS<uJ{{Gkh3V)ULI8>ISs)toMtQN(vD<Z2uPz%SlW4x2Q4$*)!$-g$IVFZk{GH?R~E9WVFt{wBKJ+LIs#i|s0$b5wHyUa@gT9O44AhZ$i_zKSn2PL!31n@~x%$x9^*4@GwHYsq!ejmjWY?5kY%kd{goC^eAW}wC(2EYkex_t@*`>7>{!QGQDCyTH!AG($*F_C*lf_26?2H-Q}6*2~ogWY{!5mmUj`c6jJg8H|>u6VW$hl-QyiJ0ZHWl<!ti4!b&15PrNIKVPc1z9YR#$rZ53g{^)k%s}uf-IcPi;^0T1(yDVZ3O;Y@(v7<`|1E<S}=g$0bgQ`(@$bo>`Rj?1ds%;H?0Axo_B4i-E!pZuFfiBh)-OOzm1Kp;6QoSpvZOU?t@D(0a;@jpT4EqU%(L6RIFwj+J?JYOBMT8d!VJ4a@i6Pt2a}Bn)u7y&3P#&g|6VivGfl5Chv&Dd)tnWE#jxt7c}-mea&h9u;*uQz*uNk^qyaQ3EX0Ug;RKwi1+>c#vp<|0CQr=yzHB0cmrzxktJ=0Xc>F?A$#@0egRX>LPE+$v*oP^k9JDtggt|TS1)=OC+7(M$bhGl7x1`0eAMd!Di^Q5K7p_1Z~%f9tPc6}fT2~@dv^TRRT@3*4{dhPe{5j`X=RzovdBDXX<1~KEj&1W083zC)cG5hO0ReP#pRj%`qk$br9OFn{Nlx{H$WCP=s)Sn8guut&0sI}E{?xEanH{#+`qm!d&8I{Q<~%<PC4(Ry<qfyb@ukNi}T~>C$gDnRaqCZ)yY@qXKydvHz$|wISeRUNrk+h#xt$S<*S!38%>IEIyD4^9vuu=kcMRkq?G~_$dhXTv0ed4^#lz$<<f)gKTq-=lG=TC?tcF2jm@er$6rCOA+FKEa3I>8p1i>|`S}35pAd<ACofJ<+~e2hzdR;VJ|2jY*T2FA?^8=WP?Fx|$yb-IgpPFsr9=Y$r1$#x*~x47?B&Y~AO*EEkx9VR)M{jVtlP!PH(%hG7nj6wLnKt1fI0!3B5gqn@i_M)UU(=)Jk%yk#ln7Z^78nL*Epp6{OtAFTe0L19{WEZP6h^%zHPo&y$~JQ4|_eC;6KrejCmYf*zdi|vvc<it_!l;aL~D9H~k3xu%RCNQV{AkjF1k}!0d}Irf;)r&Qq5<I%F|fw<xx?oj3t=uP&Z~wg&>cK*@`6%_z(ZIBAxkfmw=ZmW?AG1EMff_862H)GkMdkH(u@JpxrGU|tlN$}l%}iAVnpeOhb^3gr!`Im~a2Nkp(`HlDS9s|Lmz^at!yhh_L@pGK1<vsTH3N)9_Uu5t`ibhC%Ug9FQ^=b7?6q31Sw@~nFB;czfqeN_J%aCU%=k0t<swQPbYJ|<SnKB=rd)m#UwB}&mk4>&n{&^yEu6rjQhgg%<m{Zkq4WIZEu0mEdo$zb1{OS;b6cG=wOb+a1u#7Y4T&XqWD(R_B_&BKD52!h&z-k5p5Gw44Zlm@9JW&?$?gB))NEwYE^{w{X6*bYjWhxkm@GpwF%te#-?WMj3QjF}DX+0dR0%UR_78`ocWsf&&a5Tm&=4~cw)>JlP<w;2m;01&%%!UCraZlFG4guBl)CMhBcs>q0tu?hazW^bI~!4o+Z;DemIctX1wp4n#JB|kh`hrFMs5$JZtUfYVFMhWmI9KL(<abn%gZxN^c*o#$UP-`$(Tf~?cU}fFG2=8_5Fwq??j+NEVcpAacY#KIdnqX{hG1R+&mFR1ZvA_$GT=jtA<Y3gm4ZH$GbbjNaXYdfs9vfY?^dyucIqzVK{@4KUgI>^~>O}1w_!Wr8oCjnFzj^^vP}DH^CiE_Ns5CNo7CM>nk$Nw}9OUT?4Ss~P%TPNFrs#28F5<kh=Vd!(B|yF6>`Mf7l4VI|PL1b69c11zM~=+FXl0;L9<mRz_s7zB$dY$x*^Pw2N15%~3|&Sr>ptv|3>%oLS-`Ue@*gZ&Hqs_Jw)#*Sriy=MMqcx(wIl*IY%?#8J;Q;ilfJ-6m01hAB*?7ecmbsQUYf#gH%-LYW;4l6yj;x}u>8WB#nv{HbaqC@vvcG>Tqr<Q+E~+(;Z{orv?hBJOY8L<<A~APY;I$#h9DQb>|1`-I$~kj1+_wI+t1;scd2=9HZZZ7m-{eNSXQYx^yk2-X06Uxee{`|n#=+^*m4B1;U~*53fx)drE}1}W;}O;>7hm_i|zh`#jE})wh=@}9lb1(@Npd{DJ~@9%!3LT5q8{P#^E<hZmOEdY2OP1IJ^RGPEt^WzyxzZV#3TKbkR7Iv<5xvge(^87TB{AG_Fkre5Rsp3-}da!3+}om^K9IQ8^s{0bfaaH%G(nG?SS|@>4-*uu3ED;(-vp2SBH?`y{1}7!xM39Uva3eMCGrQB;vb$3lh=Mh4CU*$BiG&}pnX(g9B8MgQ<o+U6uy(mv|BYjbo8w(Kn9+>C{q7UNjZ56+{YSf|_}u`HQz5ynuw@X-A$#5Hv8Ln)BiR!h8<X;o56ba1G9>(KZB*0QNsHgMD{rj4~X)Uf)f((pqC3t;FVOl4ZTIIgv4A{yfPp{We9tMt?*P&p_Se(d%92&{VcBJ*Yn*OT7ik{8=Ga~{D?Iz6oRLAkB;&0~XF2MZH~elen>hWKbi^t0*jc&xf^0BRq1*Qs8l$OPKDS|yBtvJK2ey&S`EenE$m<^n4#(Gh}Dx^joq!@<O7;#3k*9Ick3uP#ui=!A^n2bU9DgS!6n22!vANRuLSu4&`xO-YuD#&y%$uxr7kja_xnM(Y5qw>BoAgIpVJWNEh|IDPwyg=&yZfW!uFGMx(QBGV6Q9uxiK{<c1L^{=~X2OMsmrY+tj6&QyFV=dcUKR<=AVL=O}TI5viKQ@Rm2hBFg*0%UIUBU+Cq)XVPK2dW@y3FS;7>l5DTMaPN5ZNn@3VZ?(CVU|29O-ESAp=^Wh#VQDwkul0440$~sKWjWg9~^tV`!c``(Tyg;qL4=*2i0+1E=H-7>~quzMP=_WzO=^z#fb{@Wd@=S0KbjM8sv!yh2@Zly#!NSuw6K^1b-R%R#Kh-i&9kO-tXTD}p91rN<EY59o1w9^pB-M{bRRvu_zC8~71y$VOlu>ZBWnEs`5v#jl{;XpeAAVSA|iiVRm6?ORX*@DWc)9EZM$AQIJ%_Qt?tF(J_b@PrZ%>aZCzeT<e_CCXoetj(w1`|`Vp#C$E1C;kQw1yR=l`Ln$<nNqOl10DDb2Kkm<h%%Is@a=r>5-bbyqEOO^9Hh+6DC?wW^IM9(Md2d#^zp3D1w{6^brF>{lSw4zWs;HypwjUy<F0lPd7yh6IVnXc7sqfEfIUh<2sh1mp1b@8tOP?cc3EoO3s43O1r}`!lq|m^utkEC0&T4br|T9hQF}*F*L=NUc2KinYyWUSn1>*BXse?JoxG*|tDTGJ5eF+3%=IcArmCy;jXd_!d=BCX!C7scO5+3r7~D9dR2fi;cuM+zsUui=gwiO_M(CiOm5pZgDO@(JOWF{XQ&oYhly*Vy=+rE4bZeco-Lq~rvpV724x+oa)S;jwd3#j7s-r3CV&(kG?~P`72#aasI->5Np3b9qJQ64y<J(n=k9C~TB}-Et#6ok;i>BHs)W{FlheAg+Z-kX_Z3};HUW|yn$Q)X<m6uAfbEs*>UE`w;Z4O%~j5WSZmlFV0KGDFoTetXXd<Rtxrj8EXj)}MVZ4()qI@~sLYTVZWP-<z=tn8ukN7bR_+i$VO7B+Ga{5I1dmx1|`*-^{0tc{k2(p)gSO(uf1SzsP*kd(x@iUQdXfT}K9I(>xFS&2-mge{cRz7K~|rh!Mv+XO7b9x8lG#2cj0t)tw_%FrkgNt3jB1jxZ9iqNM~-`bodu+i@RSVb03hz?}Y`d0>OVHvM#l~<tBfn<Y_&}SQ#RNXwzKt&4C>DWHQL|3ZMrTFny$|P3g0!c>$A=T1~eL>#zrT5FKH}G0E-@jY)6}d82!j*vzj8$&!%2+cdn69v3M;6qBP_K2}Yu)U%?&#&MNZDJ#T+Mo1U_)84#)=wrn~11r@1jZ=Uv+5%wEr_N2$v-xW1SgV`&>5;8%Bp>CX-o9TQ{~@r=LX8ItKmWknP~d0ei?yGiSS6AJA!#LSTrg?w3X*)z1$m>tXjm`%jb|AOz;zi>9DY2gUq;H2AA78o*Yc6&OpSJzr#IY&A?}q*5a;zO&&Ffzi5WF?d4c8VsI31bE`{@k24T;$yFOYKN#k(s9MsiW5u65{!$x;8;_6AduQ0)c8Fq@lz#Giogn<O3J60nGIB<h7R-^4smm2voOYQPn3nB`5^A7D&bBAJvuin-47SyUIyl$aTDiAeVW1RIHc@Iq)rG#S%t8dLg4@##bILs!jhoc)`>&dl2KjP;wxy-@|RrIxP?2w+8YrhB(EwYuMo*AK=P_Y@@m`;U0ih|dWDEyZ9(*^9mWn&WUa1XyRE__7Odgh8o#Z>cGHlYc$j71pRZFmGlP{4T__C8cRy)$0MX?J)MI64K=~-drt}S_7+r~Pxc*%sej4sm0i-*6kLNw6k%)12sfPtJrsT2CPD{XfiPH>LdjVxV1Z#Te9zyU5j<O12h~?@bj!Ikv-`4ca+T8U@biIO^)?Mja*|pv<q=pu}nDb2CG1rvj>iGq3k^_Z(DAcjtFW1uc0!_eCkb{z0i!fetedkOvcakdM26Y%7&gPQ@)UTO!hl8Y*DS}#vfWKjIe<gwu3+~0{h$uNOPkcf|^d4i@<GQ2ien(Sn0APZ(++j1=a^jPg3Zn%6YIkKltO$>7v2?w=R!Wtn!-LqRgLqb&Oc(~ro&8}`3Dv!v8(n;W&_Kk^a!kWU5BfS;O0)5lIKwH`81y#qz`-m%o4v!ODI8Rzfpz33BI8l!n{zO@v!_U)fYFHBEznbH%SvphOJ-M*en<za!+)us5ABoTiFPs^bhyv7?b5YTS_W%>nFdI9Z60lxOjFB}uDzCiRofs9HJh|R#Q{tTU1?5K!gN|T5>Xl%e!XiDS9slfb?#;EC*)ZduY#GWvQjrPl<d~A<QzkIrV_#<Qj{QIH%TZrRl>!<mbnwkA&fg8`@qI8Vh@n_;&s!)%t1I;Q9)`w()x^Lm{9K|F%c~>a~zr?q-|PY*(nYB7d#7ret<Bre@@y#FtsS33nQ|awtx>B0ezW~!~Dq0lHFfWa!&w&ZqV-*c;vOlJdtPTwM~cZozDCs&COvciVdYkl<8J)aL5SsE%OFu=O|RFqNg`-Ug{MTM6E%}*UcQl#>4?+L%~IsHcP?GstE!ma}(J^%hRyC(iz%sEr^hXz`&-ExC~;%35Cx^s^Xyk$$^GN@!g-$lfNgN6HS9iy1miKEnMH4s~hC7`tl=Y!ej7&LMr=@D4*WhSL9J;Wzm})N-l<KXo)&Q>s4TA67%jBx#_LK-1*u1XEGsx2Kz*7jqxSXjNWmG-odON*93U1H5Q^RH`gTVG}2%`QuPw&FVEh-`ugn6<?-vyFL7cIrGLt29s_2j7m9#!Id<X<R@P(71(dI_biwmQ0?6SjDwvRluURgD&PyLkX`pWBcNxTTz2IsIs(HkxC~Y5sbfEVQXsK;Xu*WATog_t(EF81}YYI#z35rOh8c@H?%2tG<UyIOkWDLG}E7;5<?A>1hY_LSYfS|9W-(tz&(ZQHf%}0n@IX)bVqQRU_N5#FjkkL7R(ZBFL*!iD(X^PqOChjH&|Jbx?9sGkXq6M*x%#u*F3SWf!^jLvhNRVANPRfB_n<XHe;)2d&$Ee@aHFQ`sjAYDGsCTja{w;wDI;O%P;vGjDsB1i)C-kP5AEsWk;gl0c<F;ci=7o05Y3jhTbYluNkuqnR=fnz(r1gFY5%sYpnnJL^>!DhDqbrjzB*kM#(0?@?+oScqy@pRIne<qN+>Le0JMB}M?{2gANe1#BBf@?ZrY@|G%(1Q+H_a&(LC?V1pnGfTw&UoEaGCY?7eOMmecaPToDaGWC_<x(Pz{Ayr0!_d`_1YuGsbVyFn2~>ZXnI0b354TsK~3cLX!Vci~RSQCed}<L}i05Q&l2XFxkqFW8VwscEXVAEpM>Cy;eEA;T9r2q}%nT(R{NRCU{SzdQ{VC?xKpaE8Il5fgEGaqbPZY(M$)ic(~sm9_VBci7;r{$DBkgm^}ExkEF}vJJ1Dl(e6Qxzsz?fJRNpWK~|$F&4%JlN}!1sgOXY~+B>{#He0P76A-rW$xmR`Kos1#8{Y6#X1S)<`b@&g5-<6c0AxT&yaRJ9B#>x^k14zvEX0jRZ*sz!rydg1yeSaXXlc1x4J!-Zfx|NhvzT3ZD*_nUoL;8CD6-_5o7KAG7Jwz?vn*L+`lL)^8FysPb>!~eYsv5BRQ-Rm=%8|KS@Bkc9IWj%zL6e+;t~4BPs{^NW!%F|tim+-H%rueNOM5l*+eQBnt@rp_;;v<mSlX$TQw{~EvWJk`!(VzqHJ>p%r<ptiLc`aUeFo0!q+=MHy3Hd!UsgjAbPlgiop6rRTkg4ui|ks-3&H~XtF|vD&NVki`Qy#XB0%su@oCifoQ96YQ2V|9~A$V`JZLht`Wx5Mgo3poAJuE<F#vP!L-f*bD%qnq2n%Sz|ePh-Ad9A*rx)AL-8RnLgxkaXoexE3OWg-KXn@Eq;%McOBw1F!s}(EN-bkSxVOR7UAbwII|FnDi>JGJ?T8uxg1n3rI@hL@tn6fi?19GPwo9ws20fC=YDXXlmcx2SV0a(@6)kwu!Lnr**KOP?(znoI+>UC;btFRNe*vquXNoMssR(%2d|k3WMf>SxJ<~u(aF#>{CD&ICfy4%O*NZg~5v$Nz9&hY?*cD%BYh~KEe#SA|(Tv;PeIaSI#$cXywQMFl=z)&5533`s;zRuL=oUCzShOok8*PfCj_ho6lbq-V*G^(<&qw<DyVpP?pfnsCQzifP(IzIZZZ)9%!5_lLor&y6n=;td!9~L14-)uQQHem8TyMj?%L#$S%}JDpM-%WJ&x&+qr<GKz!S<ROm$}+aSC(zAcT;`41}n!I(4G(0@YKSi@G>xOs&s>LCzSS0`JE)Z{yIXXVoDH=P_Q_(wkVoPIZgmN>;&Sp0<mjtd9Q)A!P`W#WEhZM8@T0K7m+CWl%w|=CFpe@3^J}cSb#221(P;OPVT%nY{Op!@M)DQ6D2NH*K2I-Nf%{^{`hq*0hPrSI7%(5!8PDv%<sC9H-XwBOHv-2`jrbdGtj)`v7b;>!&ny6-KU0ySB*{E0t4@3=m*P1+REJmbp^rX%Z!6^>4%}PH-*DLE}Wq*!o<x+Q{#Vs|C|42zbfy0puF#d@x>wgkmPh3T;H4I_}ReQ`e<w-Cr&>xI;CI<lY^!Ux@!Yud%F7lOULp$4^TI%8!A|g>G?=LI6A!`QLpRTe86m3jqDz)L9CA4Ps@U@%bL>-C!kCib4GbF*0SuJQTbg@Y%8n{)W9|S?cXVDCKLBDM8og2Ze6mqYfFF)W^LkP?Rt?P#>5o4{EL|P`+xo&J5O@Fz41TbY>^j9c5<(Vug1JxGf!JHuZ*PJyW#L@>UW~pc&CZ;XfP1ocsGpwIR}%rkXIaSc{fL2*?;^m<aE3dg>LAy<l7anx*e0!aoDmYX;Q_#CWV)-$XOlyNVB4QTmTvXz31$(=dFuIB0H5LJ2f`URRnSL`N~UZezZmW?ca+P6rsjD%~GOp+Zxgw3pvN)zH|Ih*AynHE$BTbd)tyy;!NWdQQm&jrYbH~>Bx-U$}e7PKgi?ee}DhGKeA)YEKRbR7l-dbQ%jgfZ$Ewi>wh=OfwY{LD%)k-ggD)`Wpu3Cy^H`-k)3W0-O;=s8#2hZVAy?dYuMa&PG4ZV5Owe60?y|@i>q7YD{SV8dO@PDo}wec(Z|wrqUr?l$}5RJg32+egX8a9nIqb|krE)4S5i(JcT&=8W*-o4^Qc5xlrR;0n-uw~0*osFzQNSnY@ya~Gj~pm?z<2pba(5tMmL=A>VlFXffFcq#ZwS2L->6Rzfa)zI(46lkD>T@EIzPq48J23M)14B>pPkPY0K_=TEecB>ZWt5M9*ded#Ao1YpZ-5mZ;td>h2w(J}zf|J5&XvJ=hBLNlC}sf$nqz?byEKF4>}S-O;A7fwt|&JI?;m7Rk{bdGuqA>|l1!z`j%4-F@rme)7$~6-}*LUenvYpty0BR7X(Bs_wjfPH9u}eP8q0xz&~{IL_gQx4E$H=x)2bJ>S(&JKxTk<|y>@J#vP6m@T$pzTJ{cc`>fKxA^YjuJcXOJ5g%(6H=-UsCUx}O<D>HZsiQ^mB4#&g?`nONTbE;s(nDWdFPXyMVV}?T-ZVP+F-V;yy`5Lx20sL9WDBA>EnVZg?YGE`!cLLqxafdc!B3$d+)rk8cNIDz3r;3P1(VxS}O3h0;@A!S0s>cxJ5?uV(J%1h_vzBv&Gwq;+v8a+8N>^JG`B6_){l_)4I*^o=FE+8Ltb%%lt6^b@&jVrT8{TM%R@L4|-iW|00jv$3*fBd-zFi5=7vBe_fX5VJu7QwIHnM3YgjnSxxcbe*dY>s%hX??dBl5(naI-g$Ljo9FApWjIO-F$gXdZsxLize(|NvE<iP??r`e5{HeOjr{UYu9S&RWc-!n#xsNOAmbZ~r2UYvU*;}*V>3&FEFvtz6x!1O}M6YvoK@e_JL2+77xj{?o>o<R3Cx;uZyy!PBpCF&lf`LW(_W0t6?y8VQZ%<yF^tC%LjE(nu997qQi2s1&h>1Hqj@Vawr+ai=2NqV>bR2cS{hIA*w{IM=&-Tua*aclj-&ZfMAQ2wo|52gdVOjncCbkZH%YSE5`a0=um3e~ywL>q&JC|Z_!CjXGmFptEyRH;gg86&@2S&{_eg")).decode("utf-8"),
    "KEGG": __import__("zlib").decompress(__import__("base64").b85decode("c-qxHU2o$^a_{;T9S#mdj%8Wa*q#}Cb%5jX_$E6yHpbqMTR|WwvL(}|NG?g)(##q-<PQY69P$tZxEuoHp6+Q8AUFhhnSXMBAomkeRox`JNlKP?XLHEl&LW%L)z#J2_0`qAkJvSzOl&W4CY^Y}{`~9TvbQ{AewgvZ$^4s$ZLl-{{d<R*Zj|tprGDrpQRu&SJSVl_>&5F=uh`Swt{3~QM{JXwIRVcc7CULi1LpCuGYc|ia?j5`{{Dss7S(!u^q5U&p2HjlaG4jei{q~^PVwRB%@^kv$L|OSKZ&UNIiIpoltBG3N?G{v`&2+Ve9W9#7Hv97;)GWbz?w2A%zQTr{Pg3$iN<F>-)F|>$0sN3$jSI5N*2ugnPt$&w_m(GIX-94w|ZMUTYG?Z;;?CS!xNT#{63on0>n|41RHMPyVrnqkohSO_{Tp$2Q1!V*m;^c2?Hc2$t)I4-kyGWy3bznbnLtbXeNR9#$sFS9aoFaFa2@0@ePY+qL*J;O7n9kxB<ZC=N99De3I}9zMfhvOPrAtTt?Wb6MD{+hgrnTzdJvDYqeVbG>(#tU8PajW>Y7-Y_lkB19{>_{tZgwAj$%N1QU->%t=`sWKG`z03VOJo268VH`D=&M+tqNipSPCfypRqFxkePR=;!tKLpN_-`~JX?`1;|lf?JZn7i0V{+w3}d3GBm*K_<9&WqC76nGko;=CwET8UA3EhKdDj~yY}EQUG8xyi0+4OngBsj(9TBL`-`tl!F##eR#yKM7j4K-k$eeV}pX#rg2D7xyxXQl3yH`{Hx^^mEo{7s-sb_}t}j#*XR7kHUSu&MPNKd8-AhirLd^JG-`%D9TJrA~J^Mk;&Sk2>&HKn<XK88-<+83dHFnv<JZ1b?4&Rv<~RKbL(f9AQEm(tEh*K<j1M)WLe^mW*JXSV>655X_RJ0n{AiXYvVwHkXBJbc&*0jjmXouo%Gr!BAR~aXTB5kjYnPj2N-027Vy4toI;IDAUenvLlQ?0R3lqXHTveK)JxfQoWRVP#-IQBU;pPn|3PODKlJ=Gj>3<B1c_EMONV`ta`p|#O5Y7Y8U?cyi($>bf=YazMHaGCRPa;Bu-2O<9IJiF=QvdnKG<R81o5SlQ=x=ow;6oDfto6>b%1VyZ1lIE1I%egf7>YkK#=s2AeP1>9gnA35-rRc!r0k8lUOoO9m;x~BIf@Q>sSA=qtmyqUZ2!Iw2scd1R5Bm-!f+u@Q$0_7_IZ;Gb}#9r{kCKxZQi&Y5|Dz*WVn&tJ&)UCwHyZ;TIRD_M6wgJkQtW+2PBVuirvftlQaZ$uH*SPMht3$UQ&&^4LB*J-1N=7ahk@>f@-=4$5Mqb^P_&>AMU248Rn1r10v*;iRZQTD4js^T%T&C(NTl^D<PuU!A`D{QT_j=veO`+oiGNa?wAvgDG%4(v>l&YET-Dx&(&=6tT|^FMeVF^7Y#`Q(h0hh8}uIsoh>z)H^wTi{yLOZ5@L~wGZE%{o;^FwX-Wq-h73`?sQu%RQ0xiMrB>4M1pzIdUN=<$8YS@SFg^GFGM{PC#GlVUu1p!wuv8Gq|j}!AaI&{G~OwTBUqp*GSL0z$;;zchhMz8u%#UWBYtyyae<u-h%1dp+r81A_X5O?@yOkN;liZgV{g~(?s@b$9zP$Co{Gn(FWl{((Uwi0^JlIrzHB=q_k~N3+}-IubLjDzJ9@g)698X~_QrcfQ)jgEY$WRU_ME*JqCOw*0t?XN-ri`m=ST#eb$6Z?O`q}IXRZXg=k9rVCFfahj~<_IyU(8Qh!OD@Prc_xYbfb_bo%D>oqhDHqc=nXV-$eg!kV5xog~fzAIE;eM~N@Xo#Z+Kb8Nz8|FwTc%AHBVd5G0B?gaP?Qo#vE!HnYz%GXI`3|sjm6#cu?&V*;SJ9T2yfMwn58kXr>Yz)HL2QkU0XIRA6ut{7j`zLfuMYOt7b?6FH2qbCcbVL)=ZG$1rW1AZGNljb#2u094K3LPR7(<sM026H14CL_)mZfFwYqW#P0S^Hq7!uprXD*8O!T!_X@>);#Yt&ELllBN(*1kYXP)VkO&<!92i>5seA}6yf6b!JKyX><*yTL!Ol8NXyNOY4RSCOuEi|RCa(%anys|ued%JYbx>lh1a8;?HhcYE_Y^{>%^?!i7Z39Qv7h~ft@Y1JS|BSFkG49c@TCxb~&Z)`Mh_ZeuWHcNR-PeMmnZ1d+}DRy2$%~uHsMlnEd44<Jm;Q$2y6hNqbAO0`;4>|Xs<_9C4ja=z^AbW#X;3hut1HMjp$X~xS?x@YwPhk=!(2QDd0>sSp#%N&AreRvxEV7=$m=3rl>`Moh&~cK0q8}Szv&=#?cV{Vxbg;2QaIen4+-DzT>pN+GB++e(t4pvGPAgauXy(9BJ3iPjSiw}L7Y76lfKX;K(1tg(I#BAzii!uNuT)kC-%uHek(RY3ZLne-_+XB0DJBylIzcR{k<NTb!AT9eB;KT9ZNLaSP8{>lGfl*}%_eOcr(`C{NGdm&*a$rYnwtK=I0GKI6*BPzP{QAHq74i{Fy3h92c8XrGrk0+GvTT2jrTR6#B<@ibAojQo@jIAC2}x0^!QdFh!n_S4KyV3&W9Z@iDKIW(c<Gw!Cca`lB`K#1$lffrB+FqlaAwgAPhZjVozY>dVM1<fQw1*<4>Cf&WH#7__joj<|PG}hkM092ZAcY&Mfr5opIA@?roBHHW4(GJ)sSl_cYO|Fj-Cl(c^I4;UW+k?nImQ6ES-+S`Qhwp<i2Im74NbLK-=+2w}<J75Mou074JkQ4Ff^N{hVJARR)(CDzBlXFns^zT~?#RIx>H0^!sJjBPn-cIv-};h)HkW3lE#!ZK_#53xMy;1r}L%EmsLy%w$)Z(!hz7(-Mn1rH2WuM?o{=l#pkdz{2r+`$OR!W^7{`Hy<v428Z9u|sG#gub&y%=<#uh_+K7QJOmF@=!S}%1H-Gfos}oi8D8?LMn;|eQI9Q*&o2UFg2r=ZRl1lx@tWQw>y=t9}0*7sS3zchqp->AUKmy%HN-82!I*Asl(A_TaE-3-nCk80Im^xnK%<gI8ZRaCV$R0Qyz@l>}0<X7vR!GFfpF*W&=`iv<3!5KS{>nP!;R|po8+}L@xp;sPiH)qDv2?2!rW$vDnQ>^%dT%`q2iJh7z8m3$B0@fwT%R3{6giLKM*t?JGqtZ6Hh5*crO(Hjh(sM7qz^&ZKjmZc$vbf}>cVh@%i-AG}=2!4i<_k(P@f*8|qfouzjLx&usEByE#uQIN5ig1ZQr${{cl1EO2txr6DJZpA*Y^g$vMgC_Q9Vdstd#1p21gr#W1M|xN`h8NkeLf~5=RFG5+qDGKMn`A)J4<g{&JiwYZA&brJXgn62f(y4>t_Y3j)?HJ3t*Ke{C6~?)<G^98=3rXQevGzMS2IKfNn1|I!UdA~9?G~6X+FlZfFq~=PNm-^I0+xW2WJZ$_gUygTM74~%7kMbjB=wzM~z}XxO9-_!uL-p#)1!eyYURf9M78-?I<Xoh^TdC9Puo@v;ih)HA{&tfHZP_Cs6So`;%GXRQmIAS;s-vp|9M8ADsEV499?ga$GI~R>timsBp#jn;_HWfnX4JzIP4}W(d{Oey`0!G|u|lZFcK>*`<x!84=iMyB+wp-FXU1=awQPeUJ=KD+F}r7<3^SCD0_>0Hy<j(dHx_blcrwy$vkAm2I|%%2Lq0N|huX*9mW&6f|4tOn3qkGqZ1jSEE~-qI71B8^z`ZZr&{4sQ9kf<IuJ@p!|^bP~hQ+QH-*XE8nrNNeq<lgDn();7Y*rJ75W1W7RfdqXUh8V3_<}?s9C2Ee^p<@a=P!iXDz3P6dUh%*}T?zGLTk4OBqiv9qlUaH%Ph{vA68w<7STz@COik`=*4tsVs$TT96wqs$CLP-Uhunq^rO+A$0{wfPNrQ)riBi@el&5TFF+1&p*BC|SNHuxW&Y0;4(e$BP;)@pVm5*L<;LbnwM$)pYW$^kL+uGSmXILLy*`eE}@H`3|I0@vXF1($I<1%Sh-S#r!Y~;~fXt6*_D-MGXZb`1t$87h8K#Eq3W-GbiXktD3E+&9njBW9-xZ7Z_<g#s@REYb-rXWz;lKbIV$_W;pkQXl^ZZGPL_}y<ZJX-3a^nx-FtFiVjCNXNpR(5f|MASRZy%>t#Jj`woC(ILlORKC51p>_n)m*^Om2sriUyz&8&TQr8GGH_fVstFTgORA}bb29phl6NUxyYuFwD3}Z?Spz4gW8n6a)DS{f?ECX1WjR@+d217E>YIJG_VKb~o)>#Hwx9-yngSBSC6KyaoENiK=pi~!p(I%7Lx=;8JdnlGjU8WpQg(Xu65Rw}h4lB*61EEXUV_^k7)})GRR^?G5VF4AAtU53OrUMq9lW3Tt)mFt(MsC$^EQ+$~8cPVbqR5>kxLudq965e*6q}Y}Z<hlmvk!9?2)U>cVL3Vp+fuee`Awy#!RGd`Vi2mU6kDhRM@zL~;21qn5Lh|la9&zv0$m#H%6Wn|)(R}?b5)7Wz)A5v2aFiBngeGM&9W`v4<Dnbb#*4-(f3peCugpVa!!$!c+eHzV_Zm9kVc&w4B5g`DoMGJ)wkEHKBrj8T*OK+LNZUSO}Sf%=^t|}*pLNfC)8?DwpvtMEgD)mbFxS0Fjlkd*Q$PB;P<kJI)P(KDymab3K)<#vry7fq2rD3G{meP?1Y!36W!eBe$`?!h)2bE&)HJqF$jlc$Uv(py2NPT2CVOz-BOdmqJA!KaZoqx=d7!$MiPnOd{oJ$_$7rLs*PN%hzi}U>H-zz4GxP0@67$wG(c+^m_(v4TGAlc6<GvwJYZI)s>}qoPPJ&Eq|>!n1J_6j0jMclNDft$fr#r9B$&IYGKiQbuKWUqsi^pbZFj--QwTyCOu$_gi%3zpFl$!HBoduQa^q}h#KOMYvXj2}K?}x7GAEn_y#J!x7DNVAgUG!W@oC*+5*_vjW8*`--|3F;erA*c0>?O%@o~==yLkQWPItFWE?S&KaoVSt4|;IqW@DN|-Dy&Xfos`82OHEf{}xn;vAmveP8$;K+N|tx8*@y&{__&dr4xDqMUV#CU_~OB2{IGR2K+O1l53vyA4iX2l$bJ>Er4#1(L{LMxYH~elpzE`^?_f&!eGDn^f<f+3Ss{|-+mAi0g&{_P-PPuHM*#&@Od-41bl+3O46b)f1$g`?Hewq46=Za(S#a}qPYz$3iEpjn42)gy*BH1cCGfRFx43MmZDIyRh}tzB%`24T|#S#m6tpK{%TTvDDCXT@%&k?`9fX2*Q8>DKwctC^XMX(g<*SHs9X`B-A=E^Ht=T`W9?>I3$VlbN8JW|cuyo=nKO(E?l*V0y{E`wVJcrb!Pust)58ezH%kcuj5NtEQGlY2m?dUtRTvLRR!O4SSmM(_m(4@z?h)m>-RD3$fGA#e;6?Ob3R+%TVd^-jD@EIBXk#N~cSA?`?5nlVEveoW*uk%Y>RySeYIMd3FypbDjW{B~n@~jz{$UyuEb@sT;@hq=Sv0g<Z=vl~Ray-Tp4wD1AwnNj8xhJM9<aF&W|1%UQwE`5nGe5E%Iew*eSOM<vRaMps&x^~s}fCr1Gs-Fu7vMZf$tUKdj<Gj<@jC=>zn6S%{X7xBj>@@3cMTYQ*eBK1<P~pA21Jt+6#PJ`1PtjZ3AJxbLVmqgHPto!B$vcn)){1d{Juv_Nnbri@BNjs8z5ky}^isEAfV$(UdSl-F+s2G$+2GPm0NDqMuD_fqQ^C_cb<}0nRfVrZ?a6C?m*Q&_i<<f`hP^xer~;=1;I!;xBkx(3`cq>6K`D1tTq+(p%oNTuQhdZ)ZHa<cYeLt|=ebaWh;#I|?^Z8o+8By_V(VY2uI)05EhGW_~#1`kERgw!Vd}_QU<j<p{LBIkDDNLbY5fw0mVQOK@=K!epItCo~5{&|&W65jwJY#ZGV+4b8UiZ3c|7kc)7lBP)t%CUGa)#SQ1V^`w{?Y>4FxTsTU(GP|hmZBqA>Jidl06Db;r`}gen<S`IDd!g*5)^<1m&8|pgNin$^H*V3fmfM8HPW{}^#Q-$-`k18KX16$<c?QU}{Po2dl_*U6yWO>8{sM(^?-K*SE#+(e5i9C~-c}?iQpRfVhE#P^S2Vk-qS><=nyX8!zPNU+TDY?_i#>|9M5*<FAU!Mt9$q#?=9N|zXOiLs%I=uz@@qk^d^4Z6qcsZ7)S&W7hZ1(o3K`>D=w?=1v$Nrf4ci-ib>(>GKAQ?BzE%8keG$z;D=xMR+cUyWLHB`iz38c>H+nM|KJD-gu>HJ;-pT?Y;gj?`+DznymYLC@U2gj_ExOI#M~MfX4YYCtKelr#U7;rhK0ayWBhRz@p%6(l57imRECdEzBadq7F(IHgtQp-U9uy?4NKG8=u)VzQ_UgKBf3S4^)v(NJD5-?9+6h?+qVO-%zJU&=AskmSc2Zo>#neBoOnrk}{$MK746jSZrpn-Y=Goq9zi=$tpJrGJ<KUqX=i3>uqnSmRodEx%Jphp2n558<6s2x9>^CV%Wt`e)nV+}L%q}+@`u&OkDu`2+4Ec-==EL@2ffAu_EO-z^w?tIL=E-&k6@yAtN%dv!yh7}4%w~|p-dQd_9@Ud=R>U&zAz_~TyJoZ#k4^Pg>?0!aMG~pDXrW}d(#c)ZXB0j}TX+t&&A4jKj67SII41<_4;5=|5|+8WAp9476KQARqZ`4jz+9pXZJ5gW0v+Oh?xBbnUEW4+6pB+T4UIvS$e<8#(G9$eqAZK1YM^bL7TO2@7EH3cBvV2To&tHu+qOLL3FaxM^ML1B5?zCfoAVy7ZQvn3Nun9%>dN#SHN!<0E)U|d9~02{q_Z9VHK#R;;^sLm<ub)U4L@@NAI}E;6=qrP_*A0A2SnC#Q$P)X6({TVwe2{$eWvavQQ%G6b9#d91oUE`NtCtfnW17+WO)V*Rq?%mn=5w!8-kvk%v+JJE}SJwo6!S(RMhc9XO734({iIzrkBC;5LM>LP5A-TvUs5uH^v{ej90m&6p(EdP?>DbF{prl^9<cQpW5)lapiag@V^<(?KTS+wx#Vu$_*(UFHeuZKuh#QsWrKtHFuwVCNS9-KLRiG!Jthw?nj@XkwE>kekI43G_g1+T29mq)T#(H<-u5#+psw2cASB+g3DAqt@Ltrng9s$(h-zC{s_hzEs;G?dsuh*>UGeKkI;`7I1<1OiRMFmJevEcfqnCowfi_%<f>sHW_21uSO)*pbs^xE`)gT(yK|x#BdPh4pd1f6UuGH@Wl5sIpaT;{MWDHX&Glk^k5YwJiz;E`dWh~3%c997;Ft#j9be5tCHY*3U9mW|w@$(_rP2)RVKyPZw91a>HPx)<!srpl`UXTp#?6QD?tx$*$wb{e^PW;j^<WOBKTP>tN&LNMfixxV)A8wgdo_38Tqd@fA(vdgoJ9G~b>rM?b5h+KU+Xl(8c9iILg%MiYCq^mgo=+y3jI+!t0>CxSc!1~a~&mz#nnNq(0>nBeKAyw3-Mfb(yG~xCWcVsIaqKe22EpK+IV!xs7pc%tHbk3{4ys2H>cRw%-3x0Vdn3o!Njqcnhh;MRQ8pmW?tp3mE|}r)W{n&Ol*c~#ah8W!tPxw|1Mu9xnH*`(JQaJ-)P5pRp(M`Gi){P7A)UQmR)!a4l3;u+_!<C_5K4k6Y7VFmU_<01^{+{S3AWlVPTjj&lt>42SMlCO(sz4-0<=mh<x7$u<YwsMyTdbvAe5eHx^&fO<++BeTx&%28J?t=tdrhg1#}!#+%O#3$MW$>l1-DP;|W6G&a%xMDY`*vxI}^;QD@^mw;z8!>r%4D%Y@#jlcZvH~-DPD$WVuu>icWVxN5gV-!*8IHMGQ2`}r;P`Hzhdq0c_l3#P!99$W2P6%`*U@h^J_rx3~-_G#ftPl@fAX&hmal8o7#I|>awMtIZXq&7_TbeQ=Fb>rmuS$4K6{GACbE4w71#~6zWa*NcFuK8$JRkq)`Vs19a5Cko4xWfJLDE8qh`!6uAXQmuxH3_;KJWkd_sYCWWIa4Ww$|K>BMeJ4-nDL#qM>P6K*L*J+0H1giNaG2bcq-ID7Qf=Y(uGPCK;?7@9_w-JN4k9al43ef$JG_6(}j4o)NI{eUU@WKP=gb(qK0YMx3qLD$d)K$8eSn4Q1T5u`iB)f@mq5)G?@to+ZOXh>?VdtiK9kWgV|GINa0oKmOt4f6(Q1cx)tHJ#VSeu8^}_mD(jg4-kD7@mFkdt}O&LLGv%aWoOEuaF}VcB-HT5WwDZA@?h0U>clnb6hRf7Zum9JJC53THBtX*w=1*O{LsDRY2V0jH`iEsx=)t?|MXudTJhE-fuj(p)zOw6YeTIMB3pY9c*l|)#qK8>1zp=@%6prvbq0hj?wvd>U2o+SI<?Wuo6i37yWjqS9U`14nK*dIBg#5F`swjM|N7sJ23JhW8j$${y+#$+gtIujR~{o@DRp@2Ix#mI=B?t!9W?rF2hG0I!F}h*8|~hvnE=a+bpB;D!}FEJpxUB1<&zngYE!P<Z=t~Bct(Lw;URFA8O!xut`$V3kXNc4uwJ&S##ZpibJQ@`u?^xZ57JgcX*ptT1`A`Oymo8V!s|(}y*0sZt_OBUg56mMtO67ISOs=Zg56sO?8XwXO;eOPQwOszJV&0UHPesZV-)J+pMuQC`vD^trfAs=;c6H*Erfd_GWDGk-Ls+t2?r~<y@ti$r@%tw<8|9>R^L?bom_jh7IPsEG2=1k;s)CMMBIw?k<>MavMXA5hHHUutiB{FwVZw{5AcaC(`xPumaP%8T2r<>luYiAB@;=(MpEgwbDm4V#@TG@urFU9GBcXdz9StR&QbmNr_gs{U5RUcXC5e@`US-K#<a2QI<ln+1wU?oTi)7Pzu>fT9tC@}@(g~w<V!&x1GxEMKVTnKhZAUu{rp6%SKI~q$+&GjKAZnP;<JabSLKN3(q+9a^W?`mYy6X=jvVyUaE^-mGG6g(moVPHuq+CGEg5HXV)p+vC+GM5%KW(ezTj0XJ^o}Y-NaV+%o(07FdJ{Gkp$WRr7LeFt6dY?l-Jq}rO*7<!=|Oy*}xyJsr>6Ce*cq_7&x$gTk}0CAm!gS96)qMmLc8qr(K9z$!5V@mc?a40H;H@+~GRVyO8P8<vo#ko36gIz;BTfT6Y5zYbsN(eYJ)UHU%pZ0sCxy8fgH--v0smtA@b}TT;6`UL>;T_a3Q!EQTPZEY8#2mFwB)vPaA}mzR`>^2WRbUGHh<9sQgW{V)^Ws^3Rj=G0$<SK&GKwR7wEMORwx{C!u_F3Zn9(US466<Cc4^Xj>eRYyLWbBg!ZIOS14;PK$I9r9d9jY)psk&Yj6tb?ZX5^tsMBLm>&n0T`-dO$t)1OdiA@*Q1b*V}D1o#PRQKU`d$iD=_SsYy`rKVh&a%Tqs;<>h3Fdj_La;{>^3SW@5#+wMGXvvOQipkIy}rIm#-bpUi_Ibd0yIFw)7iKpy}J9&@JzihK}@cE0|Pn)hyEiQem?9u2!&;8}cQI^MblLy3g@40hE-IS?cnsV=96}mQAmmYEzYxxeVYU1v2ac86{j@ii7o5%fr^ZVsDhaKoQdL1mk(CZ+-&#MgKAC$Lw9TXRki3rt!ym$-%ZqYqsSX5jvcA(!ccA#AZCPUu`%5`7|<!xYP=q<Og@rJqdGQ$6!Ma#$AGDBy|ZJQ*7Z6iC{wv;=9H(UP;c83MV")).decode("utf-8"),
}

SEPARADORES = {
    "Automatic": None,
    "Semicolon (; )": ";",
    "Comma (, )": ",",
    "Tab (TAB)": "\t",
    "Vertical bar (|)": "|",
    "Other": "other",
}


def detectar_separador(arquivo: Path) -> str:
    """Detecta delimitadores comuns lendo apenas uma pequena amostra."""
    with arquivo.open("r", encoding="utf-8-sig", errors="replace", newline="") as f:
        amostra = f.read(8192)
    try:
        return csv.Sniffer().sniff(amostra, delimiters=";,\t|").delimiter
    except csv.Error as exc:
        raise ValueError(
            "The delimiter could not be detected. Please select it manually."
        ) from exc


def executar(
    tipo: str,
    arquivo: str | Path,
    separador: str | None,
    grafico: str = "Network",
) -> None:
    arquivo = Path(arquivo).expanduser().resolve()

    if not arquivo.is_file():
        raise FileNotFoundError(f"Data file not found:\n{arquivo}")
    if arquivo.suffix.lower() not in {".csv", ".txt"}:
        raise ValueError("The input file must have a .csv or .txt extension.")
    saida = arquivo.parent

    if separador is None:
        separador = detectar_separador(arquivo)
    if len(separador) != 1:
        raise ValueError("The delimiter must be exactly one character.")

    nome_modulo = "grafico_go_original" if tipo == "GO Terms" else "grafico_kegg_original"
    if CODIGOS_INCORPORADOS is not None:
        modulo = types.ModuleType(nome_modulo)
        modulo.__file__ = f"<{nome_modulo}_embedded>"
        sys.modules[nome_modulo] = modulo
        fonte = CODIGOS_INCORPORADOS[tipo]
        exec(compile(fonte, modulo.__file__, "exec"), modulo.__dict__)
    else:
        codigo = CODIGOS[tipo]
        if not codigo.is_file():
            raise FileNotFoundError(f"Original source file not found:\n{codigo}")
        spec = importlib.util.spec_from_file_location(nome_modulo, codigo)
        if spec is None or spec.loader is None:
            raise ImportError(f"The source file could not be loaded: {codigo}")
        modulo = importlib.util.module_from_spec(spec)
        sys.modules[nome_modulo] = modulo
        spec.loader.exec_module(modulo)

    # As únicas configurações substituídas são as já existentes nos originais.
    modulo.CSV = str(arquivo)
    modulo.SEP = separador

    # Os nomes de exportação dos originais continuam iguais; somente a pasta muda.
    os.chdir(saida)
    print(
        f"Analysis: {tipo} | File: {arquivo.name} | Delimiter: {separador!r} "
        f"| Working folder: {saida}"
    )

    if tipo == "KEGG":
        edges_df = modulo.load_data(modulo.CSV, modulo.SEP)
        rede = modulo.build_graph(edges_df)
        if os.path.exists(modulo.SAVE_POS_JSON):
            try:
                with open(modulo.SAVE_POS_JSON, "r", encoding="utf-8") as f:
                    pos = {k: tuple(v) for k, v in json.load(f).items()}
            except Exception:
                pos = modulo.initial_layout(rede)
        else:
            pos = modulo.initial_layout(rede)
        janela_grafico = modulo.DragGraph(rede, pos)
        definir_titulo_gip(janela_grafico.fig, "KEGG Network")
        arquivo_cores = saida / "kegg_category_colors.json"
        carregar_cores_kegg(modulo, janela_grafico, arquivo_cores)
        if grafico == "Network":
            ativar_sincronizacao_cores_kegg(modulo, janela_grafico, arquivo_cores)
            # Retira a pizza da figura original e transforma a rede em painel único.
            separar_rede_kegg(modulo, janela_grafico)
            figura_escolhida = janela_grafico.fig
            nome_sugerido = "kegg_network"
        elif grafico == "Category pie chart":
            figura_escolhida = criar_pizza_kegg(modulo, rede, janela_grafico.colmap)
            nome_sugerido = "kegg_categories_pie"
            modulo.plt.close(janela_grafico.fig)
        elif grafico == "Synchronized network + pie chart":
            separar_rede_kegg(modulo, janela_grafico)

            def mudar_cor_pela_pizza(categoria, cor) -> None:
                cor_antiga = modulo.to_hex_noalpha(janela_grafico.colmap[categoria])
                janela_grafico.colmap[categoria] = cor
                if modulo.to_hex_noalpha(
                    janela_grafico.label_col_by_cluster.get(categoria)
                ) == cor_antiga:
                    janela_grafico.label_col_by_cluster[categoria] = cor
                janela_grafico.draw_graph()

            figura_pizza = criar_pizza_kegg(
                modulo, rede, janela_grafico.colmap, mudar_cor_pela_pizza
            )
            ativar_sincronizacao_cores_kegg(
                modulo,
                janela_grafico,
                arquivo_cores,
                figura_pizza._atualizar_cores_kegg,
            )
            adicionar_botao_salvar(
                modulo, janela_grafico.fig, saida, "kegg_network"
            )
            adicionar_botao_salvar(
                modulo, figura_pizza, saida, "kegg_categories_pie"
            )
            modulo.plt.show()
            return
        else:
            raise ValueError(f"Unknown KEGG plot option: {grafico}")
        adicionar_botao_salvar(modulo, figura_escolhida, saida, nome_sugerido)
        modulo.plt.show()
        return

    # O GO original sempre constrói as duas figuras. Aqui repetimos somente o
    # pequeno bloco main() original e fechamos a figura que não foi escolhida.
    edges_df, df_bar = modulo.load_data(modulo.CSV, modulo.SEP)
    rede = modulo.build_graph(edges_df)
    if os.path.exists(modulo.SAVE_POS_JSON):
        try:
            with open(modulo.SAVE_POS_JSON, "r", encoding="utf-8") as f:
                pos = {k: tuple(v) for k, v in json.load(f).items()}
        except Exception:
            pos = modulo.initial_layout(rede)
    else:
        pos = modulo.initial_layout(rede)

    df_exibicao = df_bar.copy()
    if grafico in {"Bar plot", "Dot plot"}:
        df_exibicao["Description"] = df_exibicao["Description"].apply(quebrar_rotulo_longo)

    janela_grafico = modulo.DragGraph(rede, df_exibicao, pos)
    definir_titulo_gip(janela_grafico.fig, "GO Network")
    definir_titulo_gip(janela_grafico.fig_bar, "GO Bar Plot")
    escolher_cores = None
    if grafico == "Network":
        modulo.plt.close(janela_grafico.fig_bar)
        figura_escolhida = janela_grafico.fig
        nome_sugerido = "go_network"
    elif grafico == "Bar plot":
        modulo.plt.close(janela_grafico.fig)
        remover_atalhos_do_grafico_original(janela_grafico.fig_bar, janela_grafico)
        figura_escolhida = janela_grafico.fig_bar
        nome_sugerido = "go_bars"
        escolher_cores = configurar_barras_go(modulo, janela_grafico, df_exibicao)
    elif grafico == "Dot plot":
        modulo.plt.close(janela_grafico.fig)
        modulo.plt.close(janela_grafico.fig_bar)
        figura_escolhida, escolher_cores = criar_dot_plot_go(modulo, df_exibicao)
        nome_sugerido = "go_dotplot"
    else:
        raise ValueError(f"Unknown plot option: {grafico}")
    adicionar_botao_salvar(
        modulo, figura_escolhida, saida, nome_sugerido, escolher_cores
    )
    modulo.plt.show()


def quebrar_rotulo_longo(texto, largura: int = 52) -> str:
    """Quebra termos extensos em linhas, sempre entre palavras quando possível."""
    return textwrap.fill(
        str(texto),
        width=largura,
        break_long_words=False,
        break_on_hyphens=False,
    )


def definir_titulo_gip(figura, titulo=None) -> None:
    """Acrescenta a identidade do programa ao título de uma figura."""
    try:
        manager = figura.canvas.manager
        titulo_atual = titulo or manager.get_window_title()
        manager.set_window_title(f"GIP — {titulo_atual}")
    except Exception:
        pass


def carregar_cores_kegg(modulo, controlador, caminho: Path) -> None:
    """Carrega a última paleta escolhida na rede, quando disponível."""
    if not caminho.is_file():
        return
    try:
        with caminho.open("r", encoding="utf-8") as f:
            cores = json.load(f)
        for categoria, cor in cores.items():
            if categoria in controlador.colmap:
                cor_antiga = modulo.to_hex_noalpha(controlador.colmap[categoria])
                controlador.colmap[categoria] = cor
                if modulo.to_hex_noalpha(
                    controlador.label_col_by_cluster.get(categoria)
                ) == cor_antiga:
                    controlador.label_col_by_cluster[categoria] = cor
    except Exception as exc:
        print(f"Warning: KEGG colors could not be loaded: {exc}")


def separar_rede_kegg(modulo, controlador) -> None:
    """Remove o painel de pizza original e expande a rede para toda a figura."""
    if controlador.ax_pie in controlador.fig.axes:
        controlador.fig.delaxes(controlador.ax_pie)
    grade_unica = modulo.gridspec.GridSpec(1, 1, figure=controlador.fig)
    controlador.ax_net.set_subplotspec(grade_unica[0])
    controlador.fig.subplots_adjust(left=0.05, right=0.95, top=0.95, bottom=0.08)


def ativar_sincronizacao_cores_kegg(
    modulo, controlador, caminho: Path, ao_atualizar=None
) -> None:
    """Salva automaticamente a paleta sempre que a rede é redesenhada."""
    desenhar_original = controlador.draw_graph

    def desenhar_e_salvar() -> None:
        desenhar_original()
        try:
            cores = {
                categoria: modulo.to_hex_noalpha(cor)
                for categoria, cor in controlador.colmap.items()
            }
            with caminho.open("w", encoding="utf-8") as f:
                json.dump(cores, f, ensure_ascii=False, indent=2)
            if ao_atualizar is not None:
                ao_atualizar(cores)
        except Exception as exc:
            print(f"Warning: KEGG colors could not be saved: {exc}")

    controlador.draw_graph = desenhar_e_salvar
    controlador.draw_graph()


def criar_pizza_kegg(modulo, rede, cores_personalizadas=None, ao_mudar_cor=None):
    """Cria a distribuição das categorias KEGG em uma figura independente."""
    categorias = sorted(
        {
            dados["subcat"]
            for _, dados in rede.nodes(data=True)
            if dados["kind"] == "pathway"
        }
    )
    contagens = {
        categoria: sum(
            1
            for _, dados in rede.nodes(data=True)
            if dados["kind"] == "pathway" and dados["subcat"] == categoria
        )
        for categoria in categorias
    }
    contagens = {categoria: valor for categoria, valor in contagens.items() if valor > 0}
    cores = modulo.palette_for_subcats(list(contagens))
    if cores_personalizadas:
        cores.update(
            {
                categoria: cor
                for categoria, cor in cores_personalizadas.items()
                if categoria in cores
            }
        )
    valores = list(contagens.values())
    total = sum(valores)

    fig, ax = modulo.plt.subplots(figsize=(9.0, 7.0), facecolor="white")
    fatias, _, _ = ax.pie(
        valores,
        colors=[cores[categoria] for categoria in contagens],
        startangle=90,
        counterclock=False,
        autopct=lambda percentual: f"{percentual:.0f}%" if percentual >= 1 else "",
        pctdistance=1.08,
        textprops={"fontsize": 10},
    )
    ax.set_title("KEGG Category (%)", fontsize=14, pad=16)
    ax.set_aspect("equal")
    legenda = ax.legend(
        fatias,
        [f"{categoria} ({contagens[categoria]}/{total})" for categoria in contagens],
        title="Categories",
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=False,
    )
    fig.subplots_adjust(left=0.06, right=0.70, top=0.90, bottom=0.10)

    fatias_por_categoria = dict(zip(contagens, fatias))
    legendas_por_categoria = dict(zip(contagens, legenda.get_patches()))

    def atualizar_cores(novas_cores) -> None:
        for categoria, fatia in fatias_por_categoria.items():
            if categoria in novas_cores:
                fatia.set_facecolor(novas_cores[categoria])
                if categoria in legendas_por_categoria:
                    legendas_por_categoria[categoria].set_facecolor(novas_cores[categoria])
        fig.canvas.draw_idle()

    def clicar_fatia(evento) -> None:
        if ao_mudar_cor is None or evento.inaxes is not ax:
            return
        for categoria, fatia in fatias_por_categoria.items():
            dentro, _ = fatia.contains(evento)
            if dentro:
                cor_atual = modulo.to_hex_noalpha(fatia.get_facecolor())
                nova_cor = colorchooser.askcolor(
                    color=cor_atual, title=f"Category color — {categoria}"
                )[1]
                if nova_cor:
                    ao_mudar_cor(categoria, nova_cor)
                return

    fig._atualizar_cores_kegg = atualizar_cores
    fig._fatias_por_categoria_kegg = fatias_por_categoria
    fig._clicar_fatia_kegg = clicar_fatia
    fig.canvas.mpl_connect("button_press_event", clicar_fatia)
    try:
        fig.canvas.manager.set_window_title("GIP — KEGG Category Pie Chart")
    except Exception:
        pass
    return fig


def remover_atalhos_do_grafico_original(figura, controlador) -> None:
    """Remove da figura callbacks ligados ao on_key do controlador original."""
    callbacks = figura.canvas.callbacks.callbacks.get("key_press_event", {})
    for identificador, referencia in list(callbacks.items()):
        try:
            funcao = referencia()
        except TypeError:
            funcao = None
        if getattr(funcao, "__self__", None) is controlador:
            figura.canvas.mpl_disconnect(identificador)


def configurar_barras_go(modulo, controlador, df_bar):
    """Move a escala para a direita e devolve uma ação para trocar suas cores."""
    figura = controlador.fig_bar
    eixo = controlador.ax_bar
    eixo.set_title("Top GO:BP terms by GeneRatio (color = p-value)", fontsize=13, pad=10)

    # Remove a barra horizontal criada pelo código original.
    for eixo_extra in list(figura.axes):
        if eixo_extra is not eixo:
            figura.delaxes(eixo_extra)

    df = df_bar.copy().sort_values("_GeneRatioVal", ascending=True)
    pvalores = df["_pvalue"].astype(float)
    score = -modulo.np.log10(pvalores.replace(0, modulo.np.nan))
    if score.notna().any():
        score = score.fillna(float(score[score.notna()].min()))
    else:
        score = modulo.pd.Series(modulo.np.ones(len(df)), index=df.index)

    estado = {"cor_inicial": "#dbe3ef", "cor_final": modulo.DEFAULT_BP_COLOR, "cbar": None}

    def redesenhar() -> None:
        cmap = modulo.LinearSegmentedColormap.from_list(
            "pvalue_escolhido", [estado["cor_inicial"], estado["cor_final"]], N=256
        )
        minimo, maximo = float(score.min()), float(score.max())
        if minimo == maximo:
            maximo = minimo + 1e-12
        norm = modulo.mcolors.Normalize(vmin=minimo, vmax=maximo)
        cores = cmap(norm(score.to_numpy()))
        for barra, cor in zip(eixo.patches, cores):
            barra.set_facecolor(cor)

        if estado["cbar"] is not None:
            estado["cbar"].remove()
        figura.subplots_adjust(left=0.30, right=0.84, top=0.90, bottom=0.12)
        # Coordenadas relativas ao gráfico: a barra acompanha qualquer margem.
        cax = eixo.inset_axes([1.035, 0.35, 0.022, 0.30])
        mapeador = modulo.plt.cm.ScalarMappable(cmap=cmap, norm=norm)
        mapeador.set_array([])
        estado["cbar"] = figura.colorbar(mapeador, cax=cax, orientation="vertical")
        estado["cbar"].set_label("-log10(p-value)", fontsize=10)
        figura.canvas.draw_idle()

    def escolher() -> None:
        primeira = colorchooser.askcolor(
            color=estado["cor_inicial"], title="Color for the lowest -log10(p-value)"
        )[1]
        if not primeira:
            return
        segunda = colorchooser.askcolor(
            color=estado["cor_final"], title="Color for the highest -log10(p-value)"
        )[1]
        if not segunda:
            return
        estado["cor_inicial"] = primeira
        estado["cor_final"] = segunda
        redesenhar()

    redesenhar()
    return escolher


def adicionar_botao_salvar(
    modulo,
    figura,
    pasta_saida: Path,
    nome_sugerido: str,
    escolher_cores=None,
) -> None:
    """Adiciona botões para ajustar a imagem e salvá-la no formato escolhido."""
    from matplotlib.widgets import Button

    eixo_botao = figura.add_axes([0.80, 0.015, 0.17, 0.055])
    botao = Button(eixo_botao, "Save as…", color="#e9eef5", hovercolor="#d5e3f3")
    eixo_ajuste = figura.add_axes([0.60, 0.015, 0.18, 0.055])
    botao_ajuste = Button(
        eixo_ajuste, "Adjust image…", color="#e9eef5", hovercolor="#d5e3f3"
    )

    eixos_controle = [eixo_botao, eixo_ajuste]
    eixo_cores = None
    botao_cores = None
    if escolher_cores is not None:
        eixo_cores = figura.add_axes([0.40, 0.015, 0.18, 0.055])
        botao_cores = Button(
            eixo_cores, "Choose colors…", color="#e9eef5", hovercolor="#d5e3f3"
        )
        botao_cores.on_clicked(lambda _evento: escolher_cores())
        eixos_controle.append(eixo_cores)

    def ajustar(_evento=None) -> None:
        janela = tk.Toplevel()
        janela.title("Adjust image")
        janela.resizable(False, False)
        janela.attributes("-topmost", True)

        parametros = figura.subplotpars
        largura_atual, altura_atual = figura.get_size_inches()
        campos = [
            ("Left margin", tk.DoubleVar(value=round(parametros.left, 2)), 0.01, 0.90),
            ("Right margin", tk.DoubleVar(value=round(parametros.right, 2)), 0.10, 0.99),
            ("Bottom margin", tk.DoubleVar(value=round(parametros.bottom, 2)), 0.01, 0.90),
            ("Top margin", tk.DoubleVar(value=round(parametros.top, 2)), 0.10, 0.99),
            ("Image width", tk.DoubleVar(value=round(largura_atual, 1)), 4.0, 30.0),
            ("Image height", tk.DoubleVar(value=round(altura_atual, 1)), 4.0, 30.0),
        ]

        corpo = ttk.Frame(janela, padding=14)
        corpo.grid()
        ttk.Label(
            corpo,
            text="Increase image height to add space between multiline terms.",
        ).grid(row=0, column=0, columnspan=2, pady=(0, 10))

        for linha, (rotulo, variavel, minimo, maximo) in enumerate(campos, start=1):
            ttk.Label(corpo, text=f"{rotulo}:").grid(row=linha, column=0, sticky="w", pady=3)
            ttk.Spinbox(
                corpo,
                textvariable=variavel,
                from_=minimo,
                to=maximo,
                increment=0.01 if "margin" in rotulo.lower() else 0.5,
                width=10,
            ).grid(row=linha, column=1, sticky="e", pady=3)

        def aplicar() -> None:
            try:
                esquerda, direita, inferior, superior, largura, altura = [
                    item[1].get() for item in campos
                ]
                if not 0 <= esquerda < direita <= 1:
                    raise ValueError("The left margin must be smaller than the right margin.")
                if not 0 <= inferior < superior <= 1:
                    raise ValueError("The bottom margin must be smaller than the top margin.")
                figura.set_size_inches(largura, altura, forward=True)
                figura.subplots_adjust(
                    left=esquerda, right=direita, bottom=inferior, top=superior
                )
                figura.canvas.draw_idle()
            except Exception as exc:
                messagebox.showerror("Invalid values", str(exc), parent=janela)

        botoes = ttk.Frame(corpo)
        botoes.grid(row=len(campos) + 1, column=0, columnspan=2, pady=(12, 0))
        ttk.Button(botoes, text="Apply", command=aplicar).pack(side="left", padx=4)
        ttk.Button(botoes, text="Done", command=janela.destroy).pack(side="left", padx=4)

    def salvar(_evento=None) -> None:
        caminho = filedialog.asksaveasfilename(
            title="Save plot as",
            initialdir=str(pasta_saida),
            initialfile=f"{nome_sugerido}.png",
            defaultextension=".png",
            filetypes=[
                ("PNG image", "*.png"),
                ("TIFF image", "*.tiff *.tif"),
                ("PDF document", "*.pdf"),
                ("SVG image", "*.svg"),
                ("JPEG image", "*.jpg *.jpeg"),
            ],
        )
        if not caminho:
            return
        extensao = Path(caminho).suffix.lower()
        dpi = 350 if extensao in {".tif", ".tiff"} else 300
        try:
            for eixo in eixos_controle:
                eixo.set_visible(False)
            figura.savefig(caminho, dpi=dpi, bbox_inches="tight", facecolor="white")
            messagebox.showinfo("Plot saved", f"File saved successfully:\n{caminho}")
        except Exception as exc:
            messagebox.showerror("Unable to save", str(exc))
        finally:
            for eixo in eixos_controle:
                eixo.set_visible(True)
            figura.canvas.draw_idle()

    botao.on_clicked(salvar)
    botao_ajuste.on_clicked(ajustar)
    # Matplotlib mantém callbacks por referência fraca; guardar evita o botão parar.
    figura._botao_salvar_como = botao
    figura._botao_ajustar_imagem = botao_ajuste
    figura._botao_escolher_cores = botao_cores
    figura._funcao_salvar_como = salvar
    figura._funcao_ajustar_imagem = ajustar


def criar_dot_plot_go(modulo, df_bar):
    """Cria um dot plot GO sem modificar a implementação original."""
    df = df_bar.copy().sort_values("_GeneRatioVal", ascending=True)
    pvalores = df["_pvalue"].astype(float).clip(lower=sys.float_info.min)
    score = -modulo.np.log10(pvalores)

    def numero_genes(valor) -> float:
        try:
            return max(float(str(valor).split("/")[0]), 1.0)
        except (TypeError, ValueError):
            return 1.0

    contagens = df["GeneRatio"].apply(numero_genes).to_numpy(dtype=float)
    minimo, maximo = float(contagens.min()), float(contagens.max())
    if maximo == minimo:
        tamanhos = modulo.np.full(len(df), 130.0)
    else:
        tamanhos = 60.0 + (contagens - minimo) / (maximo - minimo) * 260.0

    estado = {"cor_inicial": "#dbe3ef", "cor_final": modulo.DEFAULT_BP_COLOR}
    cmap = modulo.LinearSegmentedColormap.from_list(
        "dotplot_escolhido", [estado["cor_inicial"], estado["cor_final"]], N=256
    )

    fig, ax = modulo.plt.subplots(figsize=(9.2, 6.2), facecolor="white")
    pontos = ax.scatter(
        df["_GeneRatioVal"],
        df["Description"],
        s=tamanhos,
        c=score,
        cmap=cmap,
        alpha=0.9,
        edgecolors="white",
        linewidths=0.6,
    )
    ax.set_title("Top GO:BP terms by GeneRatio", fontsize=13, pad=10)
    ax.set_xlabel("GeneRatio")
    ax.set_ylabel("")
    ax.tick_params(axis="y", labelsize=9)
    ax.grid(axis="x", linewidth=0.4, alpha=0.4)
    ax.set_axisbelow(True)
    fig.subplots_adjust(left=0.34, right=0.84, top=0.91, bottom=0.12)
    # A barra fica presa ao eixo e se move junto com a margem direita.
    eixo_cor = ax.inset_axes([1.035, 0.35, 0.022, 0.30])
    barra_cor = fig.colorbar(pontos, cax=eixo_cor, orientation="vertical")
    barra_cor.set_label("-log10(p-value)")

    referencias = sorted(set(contagens))
    if len(referencias) > 3:
        indices = modulo.np.linspace(0, len(referencias) - 1, 3, dtype=int)
        referencias = [referencias[i] for i in indices]
    handles = []
    for valor in referencias:
        if maximo == minimo:
            tamanho = 130.0
        else:
            tamanho = 60.0 + (valor - minimo) / (maximo - minimo) * 260.0
        handles.append(
            ax.scatter([], [], s=tamanho, color="#777777", alpha=0.75, edgecolors="white", label=f"{valor:g}")
        )
    if handles:
        ax.legend(handles=handles, title="Number of genes", frameon=False, loc="lower right")

    def escolher_cores() -> None:
        primeira = colorchooser.askcolor(
            color=estado["cor_inicial"], title="Color for the lowest -log10(p-value)"
        )[1]
        if not primeira:
            return
        segunda = colorchooser.askcolor(
            color=estado["cor_final"], title="Color for the highest -log10(p-value)"
        )[1]
        if not segunda:
            return
        estado["cor_inicial"] = primeira
        estado["cor_final"] = segunda
        novo_cmap = modulo.LinearSegmentedColormap.from_list(
            "dotplot_escolhido_atualizado", [primeira, segunda], N=256
        )
        pontos.set_cmap(novo_cmap)
        barra_cor.update_normal(pontos)
        fig.canvas.draw_idle()

    try:
        fig.canvas.manager.set_window_title("GIP — GO:BP — Dot plot")
    except Exception:
        pass
    return fig, escolher_cores


class Janela(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("GIP — Genomic Interactive Plotting")
        self.resizable(False, False)

        self.tipo = tk.StringVar(value="GO Terms")
        self.grafico = tk.StringVar(value="Network")
        self.arquivo = tk.StringVar()
        self.opcao_sep = tk.StringVar(value="Automatic")
        self.sep_outro = tk.StringVar()

        painel = ttk.Frame(self, padding=18)
        painel.grid()

        ttk.Label(
            painel,
            text="GIP",
            font=("Segoe UI", 20, "bold"),
            foreground="#1f4d78",
        ).grid(row=0, column=0, columnspan=3, pady=(0, 0))
        ttk.Label(
            painel,
            text="Genomic Interactive Plotting",
            font=("Segoe UI", 10),
            foreground="#5a6470",
        ).grid(row=1, column=0, columnspan=3, pady=(0, 14))

        ttk.Label(painel, text="Analysis type:").grid(row=2, column=0, sticky="w", pady=5)
        combo_tipo = ttk.Combobox(
            painel, textvariable=self.tipo, values=list(CODIGOS), state="readonly", width=24
        )
        combo_tipo.grid(row=2, column=1, columnspan=2, sticky="ew", pady=5)

        ttk.Label(painel, text="Plot:").grid(row=3, column=0, sticky="w", pady=5)
        self.combo_grafico = ttk.Combobox(
            painel,
            textvariable=self.grafico,
            values=["Network", "Bar plot", "Dot plot"],
            state="readonly",
            width=24,
        )
        self.combo_grafico.grid(row=3, column=1, columnspan=2, sticky="ew", pady=5)

        combo_tipo.bind("<<ComboboxSelected>>", self.atualizar_tipo)

        ttk.Label(painel, text="Input file (.csv or .txt):").grid(row=4, column=0, sticky="w", pady=5)
        ttk.Entry(painel, textvariable=self.arquivo, width=52).grid(row=4, column=1, pady=5)
        ttk.Button(painel, text="Browse…", command=self.procurar).grid(row=4, column=2, padx=(8, 0), pady=5)

        ttk.Label(painel, text="Delimiter:").grid(row=5, column=0, sticky="w", pady=5)
        combo = ttk.Combobox(
            painel,
            textvariable=self.opcao_sep,
            values=list(SEPARADORES),
            state="readonly",
            width=24,
        )
        combo.grid(row=5, column=1, sticky="w", pady=5)
        combo.bind("<<ComboboxSelected>>", self.atualizar_outro)

        self.campo_outro = ttk.Entry(painel, textvariable=self.sep_outro, width=8, state="disabled")
        self.campo_outro.grid(row=5, column=2, padx=(8, 0), pady=5)

        ttk.Button(painel, text="Generate plot", command=self.gerar).grid(
            row=6, column=0, columnspan=3, pady=(16, 0)
        )

    def atualizar_tipo(self, _evento=None) -> None:
        if self.tipo.get() == "KEGG":
            opcoes_kegg = [
                "Network",
                "Category pie chart",
                "Synchronized network + pie chart",
            ]
            self.combo_grafico.configure(values=opcoes_kegg, state="readonly")
            if self.grafico.get() not in set(opcoes_kegg):
                self.grafico.set("Network")
        else:
            self.combo_grafico.configure(
                values=["Network", "Bar plot", "Dot plot"], state="readonly"
            )
            if self.grafico.get() not in {"Network", "Bar plot", "Dot plot"}:
                self.grafico.set("Network")

    def procurar(self) -> None:
        caminho = filedialog.askopenfilename(
            title="Select the enrichment table",
            filetypes=[("Tables", "*.csv *.txt"), ("All files", "*.*")],
        )
        if caminho:
            self.arquivo.set(caminho)

    def atualizar_outro(self, _evento=None) -> None:
        estado = "normal" if self.opcao_sep.get() == "Other" else "disabled"
        self.campo_outro.configure(state=estado)
        if estado == "normal":
            self.campo_outro.focus_set()

    def gerar(self) -> None:
        opcao = SEPARADORES[self.opcao_sep.get()]
        separador = self.sep_outro.get() if opcao == "other" else opcao
        try:
            executar(
                self.tipo.get(),
                self.arquivo.get(),
                separador,
                self.grafico.get(),
            )
        except Exception as exc:
            messagebox.showerror("Unable to generate the plot", str(exc), parent=self)


def argumentos() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="GIP — Genomic Interactive Plotting"
    )
    parser.add_argument("--tipo", choices=["go", "kegg"])
    parser.add_argument("--arquivo")
    parser.add_argument(
        "--grafico",
        choices=["rede", "barras", "dots", "pizza", "sincronizadas"],
        default="rede",
        help="Plot to open: network, bars, dots, or KEGG pie chart.",
    )
    parser.add_argument(
        "--separador",
        help=r"Delimiter character; use 'auto' for detection and '\t' for tab.",
    )
    return parser.parse_args()


def main() -> None:
    args = argumentos()
    if args.tipo or args.arquivo:
        if not (args.tipo and args.arquivo):
            raise SystemExit("Provide --tipo and --arquivo together.")
        sep = args.separador
        if sep in (None, "auto"):
            sep = None
        elif sep == r"\t":
            sep = "\t"
        nomes_grafico = {
            "rede": "Network",
            "barras": "Bar plot",
            "dots": "Dot plot",
            "pizza": "Category pie chart",
            "sincronizadas": "Synchronized network + pie chart",
        }
        executar(
            "GO Terms" if args.tipo == "go" else "KEGG",
            args.arquivo,
            sep,
            nomes_grafico[args.grafico],
        )
    else:
        Janela().mainloop()


if __name__ == "__main__":
    main()
