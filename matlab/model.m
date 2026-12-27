% Metal hydride pairs for a two-stage hydrogen compressor, MATLAB version of the screening.
% Alloy data: Table 4 in doi:10.3389/fenrg.2021.616115 (after Sandrock 1999).
R = 8.314462; B = 15.84e-6; pin = 10; Tc = 20; hyst = 0.2; margin = 1.2;
name = ["TiFe" "TiFe0.85Mn0.15" "TiFe0.8Ni0.2" "TiMn1.5" "ZrFe1.5Cr0.5" "Ti0.98Zr0.02V0.43Fe0.09Cr0.05Mn1.5" ...
        "Ti1.1CrMn" "MmNi5" "LaNi5" "LaNi4.25Al0.75" "CaNi5"];
H = [28.1 29.5 41.2 28.7 25.6 27.4 22.0 21.1 30.8 44.1 31.9]*1e3; S = [106 107 119 114 97 112 94 97 108 117 101];
lnf = @(T) -H./(R*(T + 273.15)) + S/R;
P = @(lf, T) arrayfun(@(x) fzero(@(p) log(p) + B*1e5*p/(R*(T + 273.15)) - x, [1e-9 1e5]), lf);
out = table();
for Th = [80 100 120 150]
    pabs = P(lnf(Tc) + hyst, Tc); pdes = P(lnf(Th), Th); best = 0; b = [0 0];
    for a = 1:numel(H)
        for c = 1:numel(H)
            if a ~= c && pabs(a)*margin <= pin && pabs(c)*margin <= pdes(a) && pdes(c) > best
                best = pdes(c); b = [a c];
            end
        end
    end
    out = [out; table(Th, name(b(1)), name(b(2)), pdes(b(1)), best, 'VariableNames', {'t_hot','first','second','p_mid','p_out'})]; %#ok<AGROW>
end
disp(out)
here = fileparts(mfilename('fullpath')); writetable(out, fullfile(here, '..', 'results', 'matlab_best_pairs.csv'));
f = figure('Color', 'w', 'Position', [100 100 760 440]); T = 0:2:150; hold on
for k = 1:numel(H), plot(1000./(T + 273.15), exp(-H(k)./(R*(T + 273.15)) + S(k)/R), 'LineWidth', 1.4); end
set(gca, 'YScale', 'log'); grid on; xlabel('1000/T, 1/K'); ylabel('Desorption fugacity, bar'); legend(name, 'Location', 'eastoutside', 'Interpreter', 'none')
title('Van ''t Hoff lines (MATLAB)'); exportgraphics(f, fullfile(here, '..', 'figures', 'matlab_vant_hoff.png'), 'Resolution', 160);
