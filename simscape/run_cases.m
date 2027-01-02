function run_cases()
%RUN_CASES Swap hot and cold water for 12 cycles with other times, pressures and beds. Writes results/simscape.csv.
%   The numbers are those of the last cycle. Run build_model first.
here = fileparts(mfilename("fullpath"));
old = cd(here); back = onCleanup(@() cd(old));
name = "compressor"; cycles = 12;
load_system(["mhc_lib", name]);
minutes = [5 10 15 20 30 45 60]; bars = [50 60 70 90 100 110 120];
cases = [minutes.', repmat(80, 7, 1); repmat(20, 7, 1), bars.'];               % min until the swap, bar at the outlet
cases = [repmat(2.4, 14, 1), cases; repmat(19, 14, 1), cases];                 % W/(m K), plain and with graphite

n = size(cases, 1);
in(1:n) = Simulink.SimulationInput(name);
for k = 1:n
    half = 60*cases(k, 2); swaps = half*(1:2*cycles - 1);
    time = [0; reshape([swaps; swaps + 20], [], 1); 2*cycles*half];            % every swap takes 20 s
    hot = repelem(mod((0:2*cycles - 1).', 2), 2);                              % bed 1: cold first
    values = struct("conduction", cases(k, 1), "half", half, "outlet", cases(k, 3), ...
        "water1", [time, 293.15 + 80*hot], "water2", [time, 373.15 - 80*hot]);
    for f = string(fieldnames(values)).', in(k) = in(k).setVariable(f, values.(f), "Workspace", name); end
end
out = sim(in, "ShowProgress", "off");

kg_per_cycle = zeros(n, 1); taken_kg = kg_per_cycle; kWh_per_kg = kg_per_cycle; highest_bar = kg_per_cycle;
for k = 1:n
    s = out(k).simlog; from = (2*cycles - 2)*60*cases(k, 2);
    [time, first] = unique(s.Valve_3.F.series.time); last = time >= from;
    total = @(y) trapz(time(last), y(last));
    pick = @(x, unit) subsref(x.series.values(unit), substruct("()", {first}));
    kg_per_cycle(k) = total(pick(s.Valve_3.F, "kg/s"));
    taken_kg(k) = total(pick(s.Valve_1.F, "kg/s"));
    heat = max(pick(s.Convection_1.Q, "W"), 0) + max(pick(s.Convection_2.Q, "W"), 0);
    kWh_per_kg(k) = total(heat)/3.6e6/kg_per_cycle(k);
    highest_bar(k) = max(pick(s.Bed_2_MmNi5.p, "bar"));
end
conduction = cases(:, 1); minutes = cases(:, 2); outlet_bar = cases(:, 3);
kg_per_h = kg_per_cycle./(2*minutes/60);
result = table(conduction, minutes, outlet_bar, kg_per_cycle, kg_per_h, taken_kg, kWh_per_kg, highest_bar);
disp(result);
writetable(result, fullfile("..", "results", "simscape.csv"));
end
