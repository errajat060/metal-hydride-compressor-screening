function build_model()
%BUILD_MODEL Build the Simscape model compressor.slx from this script.
%   Values come from python/cycle_parameters.csv. Needs Simulink and Simscape.
here = fileparts(mfilename("fullpath"));
old = cd(here); back = onCleanup(@() cd(old));
ssc_build("mhc");
name = "compressor";
close_system(name, 0);
load_system(["simulink", "fl_lib", "nesl_utility", "mhc_lib"]);
new_system(name); load_system(name);

ws = get_param(name, "ModelWorkspace");
t = readtable(fullfile("..", "python", "cycle_parameters.csv"), "TextType", "string", "Delimiter", ",");
for k = 1:height(t), assignin(ws, t.name(k), t.value(k)); end
assignin(ws, "water1", [0 293.15; 1 293.15]);          % time in s, temperature in K; run_cases sets the real ones
assignin(ws, "water2", [0 373.15; 1 373.15]);

set_param(name, "Solver", "ode23t", "RelTol", "1e-6", "MaxStep", "10", "StopTime", "24*half", "ReturnWorkspaceOutputs", "on");
util = string(find_system("nesl_utility", "Type", "block")); flat = replace(util, newline, " ");
toPS = util(endsWith(flat, "Simulink-PS Converter"));
fromPS = util(endsWith(flat, "PS-Simulink Converter"));
own = string(find_system("mhc_lib", "Type", "block")); ownflat = lower(replace(own, newline, " "));
b = @(block) name + "/" + block;
add = @(source, block, position, varargin) add_block(source, b(block), "Position", position, varargin{:});
heat = "fl_lib/Thermal/";
valve = own(contains(ownflat, "valve")); gas = own(contains(ownflat, "constant")); bed = own(contains(ownflat, "bed"));

add(gas, "Supply 10 bar", [30 60 90 110], "pressure", "supply");
add(valve, "Valve 1", [160 60 220 110], "opening", "opening");
add(valve, "Valve 2", [420 60 480 110], "opening", "opening");
add(valve, "Valve 3", [680 60 740 110], "opening", "opening");
add(gas, "Outlet", [820 60 880 110], "pressure", "outlet", "Orientation", "left");
alloys = ["TiFe", "MmNi5"]; starts = ["cold", "supply"; "hot", "outlet"];
for k = 1:2
    x = 260*k; n = string(k);
    add(bed, "Bed " + n + " " + alloys(k), [x+20 160 x+100 220], "volume", "area*thickness", "density", "density", "pores", "pores", ...
        "cp", "heat_capacity", "w", "capacity", "dH", "dH" + n, "dS", "dS" + n, "hyst", "hyst", "Ca", "Ca", "Ea", "Ea", "Cd", "Cd", "Ed", "Ed", ...
        "T0", starts(k, 1), "p0", starts(k, 2));
    add(heat + "Thermal Elements/Conductive Heat Transfer", "Conduction " + n, [x+40 260 x+80 300], "Orientation", "up", ...
        "area", "area", "thickness", "thickness/3", "th_cond", "conduction");
    add(heat + "Thermal Elements/Convective Heat Transfer", "Convection " + n, [x+40 340 x+80 380], "Orientation", "up", ...
        "area", "area", "heat_tr_coeff", "transfer");
    add(heat + "Thermal Sources/Controlled Temperature Source", "Water " + n, [x+40 430 x+80 470]);
    % the source gives a difference of temperatures, so its other port needs 0 K
    add(heat + "Thermal Elements/Thermal Reference", "Absolute zero " + n, [x+50 510 x+70 530]);
    add("simulink/Sources/From Workspace", "Hot and cold " + n, [x-110 435 x-50 465], "VariableName", "water" + n);
    add(toPS, "PS " + n, [x-20 440 x 460], "Unit", "K");
end
add(util(endsWith(flat, "Solver Configuration")), "Solver", [30 160 80 190]);
add(fromPS, "Flow", [820 160 840 180], "Unit", "kg/hr");
add("simulink/Sinks/Scope", "Hydrogen per hour", [900 155 930 185]);

links = {
    "Supply 10 bar", "G", "Valve 1", "A"
    "Supply 10 bar", "G", "Solver", ""
    "Valve 1", "B", "Valve 2", "A"
    "Valve 1", "B", "Bed 1 TiFe", "G"
    "Valve 2", "B", "Valve 3", "A"
    "Valve 2", "B", "Bed 2 MmNi5", "G"
    "Valve 3", "B", "Outlet", "G"
    "Valve 3", "F", "Flow", ""
    };
for k = ["1", "2"]
    links = [links; {"Conduction " + k, "B", "Bed " + k + " " + alloys(double(k)), "H"; "Convection " + k, "B", "Conduction " + k, "A"; ...
        "Water " + k, "B", "Convection " + k, "A"; "PS " + k, "", "Water " + k, "S"; ...
        "Water " + k, "A", "Absolute zero " + k, ""}]; %#ok<AGROW>
end
for k = 1:size(links, 1)
    try
        simscape.addConnection(b(links{k, 1}), port(b(links{k, 1}), links{k, 2}), ...
            b(links{k, 3}), port(b(links{k, 3}), links{k, 4}), "autorouting", "on");
    catch err
        ports = @(x) strjoin(string({simscape.connectionPortProperties(b(x)).Name}), ", ");
        error("%s.%s to %s.%s: %s\nports: %s | %s", links{k, :}, err.message, ports(links{k, 1}), ports(links{k, 3}));
    end
end
add_line(name, "Flow/1", "Hydrogen per hour/1");
for k = ["1", "2"], add_line(name, "Hot and cold " + k + "/1", "PS " + k + "/1"); end
set_param(name, "SimscapeLogType", "all", "SimscapeLogName", "simlog", "SimscapeLogLimitData", "off");
save_system(name, fullfile(here, name + ".slx"));
print("-s" + name, "-dpng", "-r200", fullfile("..", "figures", "simscape_model.png"));
fprintf("built %s.slx with %d parameters\n", name, height(t));
end

function p = port(block, p)
% An empty name means the only connection port on the Simscape side
if p == ""
    list = string({simscape.connectionPortProperties(block).Name});
    p = list(end);
    if endsWith(block, "/Flow"), p = list(1); end
end
end
