% Reverse question: how warm must the heat source be for a wanted outlet pressure? Solved with fzero for all 110 pairs.
R = 8.314462; B = 15.84e-6; pin = 10; Tc = 20; hyst = 0.2; margin = 1.2;
name = ["TiFe" "TiFe0.85Mn0.15" "TiFe0.8Ni0.2" "TiMn1.5" "ZrFe1.5Cr0.5" "Ti0.98Zr0.02V0.43Fe0.09Cr0.05Mn1.5" ...
        "Ti1.1CrMn" "MmNi5" "LaNi5" "LaNi4.25Al0.75" "CaNi5"];
H = [28.1 29.5 41.2 28.7 25.6 27.4 22.0 21.1 30.8 44.1 31.9]*1e3; S = [106 107 119 114 97 112 94 97 108 117 101];
g = @(k,p,T) log(p) + B*1e5*p/(R*(T + 273.15)) + H(k)/(R*(T + 273.15)) - S(k)/R;      % zero when p is the desorption pressure
Tneed = @(k,p) fzero(@(T) g(k, p, T), [-150 900]);
pabs = arrayfun(@(k) fzero(@(p) g(k, p, Tc) - hyst, [1e-9 1e5]), 1:11);
p_target = [50; 100; 200; 300]; t_min = zeros(4, 1); first = strings(4, 1); second = strings(4, 1);
for n = 1:4
    best = Inf;
    for a = find(pabs*margin <= pin)
        for c = setdiff(1:11, a)
            T = max(Tneed(c, p_target(n)), Tneed(a, pabs(c)*margin));                 % outlet pressure and link between the stages
            if T < best, best = T; first(n) = name(a); second(n) = name(c); end
        end
    end
    t_min(n) = best;
end
tab = table(p_target, t_min, first, second); disp(tab)
here = fileparts(mfilename('fullpath')); writetable(tab, fullfile(here, '..', 'results', 'matlab_min_temperature.csv'));
f = figure('Color', 'w', 'Position', [100 100 760 420]); bar(categorical(p_target), t_min, 0.55); grid on
xlabel('Wanted outlet pressure, bar'); ylabel('Lowest heat source temperature, \circC'); title('How warm must the waste heat be? (MATLAB, fzero)')
exportgraphics(f, fullfile(here, '..', 'figures', 'matlab_min_temperature.png'), 'Resolution', 160);
