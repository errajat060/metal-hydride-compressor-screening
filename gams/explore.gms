$title Lowest heat source temperature for a wanted outlet pressure (MIP)
* Alloy data: Table 4 in doi:10.3389/fenrg.2021.616115 (after Sandrock 1999)
$offdigit
sets a alloys / TiFe, TiFeMn, TiFeNi, TiMn15, ZrFeCr, TiZrVFeCrMn, TiCrMn, MmNi5, LaNi5, LaNiAl, CaNi5 /
     n wanted outlet pressure bar / 50, 100, 200, 300 /;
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
alias(a,b);
scalars R /8.314462/, Bv /15.84e-6/, pin /10/, Tc /20/, hyst /0.2/, margin /1.2/, it, pt;
parameters pabs(a) absorption pressure, tout(b) temperature for the outlet pressure, tlink(a,b) temperature to fill the second stage;
pabs(a) = exp(-d(a,'H')*1000/(R*(Tc+273.15)) + d(a,'S')/R + hyst);
parameter lf(a); lf(a) = log(pabs(a));
for(it = 1 to 60, pabs(a) = pabs(a) - (log(pabs(a)) + Bv*1e5*pabs(a)/(R*(Tc+273.15)) - lf(a))/(1/pabs(a) + Bv*1e5/(R*(Tc+273.15))));
* ln p + B p/(RT) = -H/(RT) + S/R can be solved for T directly
tlink(a,b) = (d(a,'H')*1000 + Bv*1e5*margin*pabs(b))/(d(a,'S') - R*log(margin*pabs(b))) - 273.15;
binary variable y(a,b) first and second alloy; variable T heat source temperature C;
equations one, hot1, hot2;
one..  sum((a,b)$(ord(a) <> ord(b) and pabs(a)*margin <= pin), y(a,b)) =e= 1;
hot1.. T =g= sum((a,b)$(ord(a) <> ord(b) and pabs(a)*margin <= pin), tout(b)*y(a,b));
hot2.. T =g= sum((a,b)$(ord(a) <> ord(b) and pabs(a)*margin <= pin), tlink(a,b)*y(a,b));
model warm / all /; warm.optcr = 0;
file out / '../results/gams_min_temperature.csv' /; put out; out.nd = 6; put 'p_target,t_min,first,second' /;
loop(n, pt = n.val; tout(b) = (d(b,'H')*1000 + Bv*1e5*pt)/(d(b,'S') - R*log(pt)) - 273.15;
  solve warm using mip minimizing T; abort$(warm.modelstat > 1) 'no optimum found';
  put n.tl:0 ',' T.l:0:6; loop((a,b)$(y.l(a,b) > 0.5), put ',' a.tl:0 ',' b.tl:0); put /; );
putclose;
