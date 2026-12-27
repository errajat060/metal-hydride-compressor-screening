$title Best pair of metal hydrides for a two-stage hydrogen compressor (MIP)
* Alloy data: Table 4 in doi:10.3389/fenrg.2021.616115 (after Sandrock 1999)
$offdigit
sets a alloys / TiFe, TiFeMn, TiFeNi, TiMn15, ZrFeCr, TiZrVFeCrMn, TiCrMn, MmNi5, LaNi5, LaNiAl, CaNi5 /
     s heat source temperature / 80, 100, 120, 150 /;
table d(a,*) enthalpy kJ per mol and entropy J per mol K
              H      S
TiFe        28.1   106
TiFeMn      29.5   107
TiFeNi      41.2   119
TiMn15      28.7   114
ZrFeCr      25.6    97
TiZrVFeCrMn 27.4   112
TiCrMn      22.0    94
MmNi5       21.1    97
LaNi5       30.8   108
LaNiAl      44.1   117
CaNi5       31.9   101 ;
scalars R /8.314462/, Bv co-volume m3 per mol /15.84e-6/, pin bar /10/, Tc C /20/, hyst /0.2/, margin /1.2/, Th, big /30/;
parameters pabs(a), pdes(a), res(s,*); scalar it;
* pressure from ln p + B p/(RT) = ln f by Newton steps
$macro lnf(T) (-d(a,'H')*1000/(R*(T+273.15)) + d(a,'S')/R)
pabs(a) = exp(lnf(Tc)+hyst);
for(it = 1 to 60, pabs(a) = pabs(a) - (log(pabs(a)) + Bv*1e5*pabs(a)/(R*(Tc+273.15)) - lnf(Tc) - hyst)/(1/pabs(a) + Bv*1e5/(R*(Tc+273.15))));
binary variables x1(a) first stage, x2(a) second stage; variable z log of outlet pressure;
parameter la(a), ld(a); la(a) = log(pabs(a)); ld(a) = 0;
equations one1, one2, diff(a), supply, link, obj;
one1.. sum(a, x1(a)) =e= 1;
one2.. sum(a, x2(a)) =e= 1;
diff(a).. x1(a) + x2(a) =l= 1;
supply.. sum(a, la(a)*x1(a)) + log(margin) =l= log(pin);
link..   sum(a, la(a)*x2(a)) + log(margin) =l= sum(a, ld(a)*x1(a));
obj..    z =e= sum(a, ld(a)*x2(a));
model hyd / all /; hyd.optcr = 0;
file out / '../results/gams_best_pairs.csv' /; put out; out.nd = 6; put 't_hot,first,second,p_out' /;
loop(s, Th = s.val;
  pdes(a) = exp(lnf(Th));
  for(it = 1 to 60, pdes(a) = pdes(a) - (log(pdes(a)) + Bv*1e5*pdes(a)/(R*(Th+273.15)) - lnf(Th))/(1/pdes(a) + Bv*1e5/(R*(Th+273.15))));
  ld(a) = log(pdes(a));
  solve hyd using mip maximizing z;
  put s.tl:0 ','; loop(a$(x1.l(a) > 0.5), put a.tl:0 ','); loop(a$(x2.l(a) > 0.5), put a.tl:0 ','); put (exp(z.l)):0:6 /; );
putclose;
