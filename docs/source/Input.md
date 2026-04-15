# Input

## General

This part will specify the expected input of the Assetto Corsa modding tool. Some important acronyms for this part are:

* AC = Assetto Corsa
* lut = look-up table
* GUI = Graphical User Interface
* cg = center of gravity
* ABS = Automated Brake System
* TC = Traction Control
* EDL = Electronic Differential Lock
* AOA = Angle of Attack
* GH = ? Height
* DWB = Double Wishbone

## Input Format

The tool expects two types of files as input coupled with a visual selection using the tool's GUI. Firstly, it expects the files aero.csv, battery.csv, brakes.csv, car.csv, drivetrain.csv, electronics.csv, engine.csv, pistop.csv (optional), suspensions.csv and tyres.csv to exist in the input folder. Secondly, it expects a folder called "step" with the necessary step files to be loaded in it. Lastly, the tool expects all necessary luts to be existent, which will be copied into the final car data

## CSV

Each csv file needs to contain different kinds of data of the car that will then be read during the car creation. The general structure of these files consists of a header row that has the column names, followed by the actual data. Each row has the format **name_of_value,value** with certain exceptions for the wings and tyres of the car. In the following, there will be a list of each file, the values they need to contain and a short description of each value. Note that these values can be in any order as long as they exist.

### aero.csv

This file is a special case, since there can be multiple wings per car. This means that while the first column is still the name of the current value, there is one value column per wing. This means that for three wings, a single row would look like this **name_of_value,value1,value2,value3**. Besides this difference, this file has the same properties as the other csv files.

* name: Name of the specified wing for connection with ingame display and corresponding lut (e.g. Front, Body, Rear, etc.).
* length: The length of the wing.
* span: The span of the wing (i.e. the width).
* movable: This can either be "True" or "False" depending on if the wing is adjustable. If this is set to "True", then max_angle and min_angle are needed, otherwise these values will be ignored.
* starting_angle: The angle of the wing. If the wing is movable, this describes the standard angle.
* max_angle: If movable, this describes the maximum angle the wing can be at.
* min_angle: If movable, this describes the minimum angle the wing can be at.

### battery.csv

* capacity: The maximum capacity of the battery in ...
* consumption: The battery consumption per second in ...

### brakes.csv

* max_torque: The maximum brake torque in Nm.
* brake_torque_front: The percentage of brake torque at the front axis.
* handbrake_torque_rear: The handbrake torque at the rear wheels in Nm.

### car.csv

* mass: The mass of the entire car in kg.
* length: The length of the entire car in m.
* width: The width of the entire car in m.
* height: The height of the entire car in m.
* steer_lock: The steer lock of the steering wheel in degrees.
* steer_ratio: The ratio of the degree of the steering wheel and the degree of the front wheels (e.g. 15 means that turning the steering wheel by 15° turns the front wheels by 1°).
* pickup_front_height: The height of the front ride pickup point with regards to the cg in m.
* pickup_rear_heightThe height of the rear ride pickup point with regards to the cg in m.

### drivetrain.csv

The most important value in this file is the type value. This should always be the first value in the file, since it decides if the rest of the file will be read. This will only occur, if the type is set to AWD, otherwise the remaining values are not needed.

* type: The type of drivetrain (e.g. AWD, FWD, RWD).
* gear_ratio: The gear ratio of the first (and only) gear.
* front_share: The percentage of engine power going to the front wheels (0-100).
* front_diff_power: The maximum lock percentage for limited-slip differential when accelerating (0.0-1.0).
* front_diff_coast: The maximum lock percentage for limited-slip differential when decelerating (0.0-1.0).
* front_diff_preload: The minimum necessary torque to make the differential spin in Nm.
* centre_diff_power: Same as front
* centre_diff_coast: Same as front
* centre_diff_preload: same as front
* rear_diff_power: Same as front
* rear_diff_coast: Same as front
* rear_diff_preload: Same as front

### electronics.csv

The most important values in this file are ABS, TC and EDL. These can be set to "True" or "False". Only if they are set to true will the other related values be read. This means that these should always be at the top of their related section, as can be seen in the example ordering below.

* ABS: Can be either "True" or "False".
* ABS_slip_ratio_limit: The slipratio limit before ABS engages.
* ABS_active_at_start: If set to "False", then the race is started with ABS deactivated. Set it to "True" to activate it.
* TC: Can be either "True" or "False".
* TC_slip_ratio_limit: The slipratio limit before TC engages
* TC_active_at_start: If set to "False", then the race is started with TC deactivated. Set it to "True" to activate it.
* TC_pulse_frequency: The pulse frequency of the TC in Hz.
* TC_min_speed: The mimimum speed for TC to be activated in km/h.
* EDL: Can be either "True" or "False".
* EDL_active_at_start: If set to "False", then the race is started with TC deactivated. Set it to "True" to activate it.
* EDL_max_brake_torque_power: The brake torque ramp on power. If it is 0, there is no difference, if it is 1, the fast wheel will have twice the speed of the slow wheel (0-1)
* EDL_max_brake_torque_coast: The brake torque ramp on coast. If it is 0, there is no difference, if it is 1, the fast wheel will have twice the speed of the slow wheel (0-1)
* EDL_brake_torque_power: The brake torque to apply to the faster spinning wheel on power (when accelerating) in Nm.
* EDL_brake_torque_coast: The brake torque to apply to the faster spinning wheel on coast (when decelerating) in Nm.
* EDL_dead_zone_power: The dead zone for brake torque ramp on power (when accelerating) (0-1).
* EDL_dead_zone_coast: The dead zone for brake torque ramp on coast (when decelerating) (0-1).

### engine.csv

* bhp: The brake horse power of the engine
* altitude sensitivity: The sensitivity of the engine to altitude.
* inertia: The inertia of the engine.
* rev_limiter: The engine rev limiter. If it is set to 0, it will be interpreted as "no rev limiter".
* rev_limiter_frequency: The frequency of the engine rev limiter in Hz. Leave at 0 if there is none.
* idle_rpm: The rpm of the car when idle.
* coast_rpm: The reference rev number for coasting.
* braking_torque_at_coast: The engine braking torque at the coast rev number in Nm.

### pistop.csv

This file is completely optional and mainly exists to make the training easier by being able to quickly change the tires and recharge the battery without having to restart the ingame race. If it does not exist, standard values of 2 and 0,2 will be used respectively.

* tire_change_time_sec: The time it takes to change a tire in seconds.
* battery_charge_time-sec: The time is takes to charge 1 percent of the battery in seconds.

### suspensions.csv

This file defines the front and rear suspension of the car seperately. It also includes "heave_front", which is the third spring of the front axis. Heave front is optional and its inclusion can be controlled using the value in the wheelbase row as described below. Only certain values are needed for this spring and will be specifically mentioned in the points below. A single row in the file looks like this **nameof_value,value_front,value_rear,value_heave**

* wheelbase: The longitudinal distance between front and rear axle in m. The actual value is only needed in the first column. If the value in the heave fron column is 0, that means that heave front should be ignored. If it is any other number, it will be included. Makes sure that this column always has a value.
* front_weight: The percentage of the sprung mass over the front wheels (0-1). Used as part of the cg location calculation.
* ARB_stiffness: The stiffness of the Anti-Roll-Bar measured at the wheel in N/m.
* cg_wheel_distance: The distance between the cg and the wheels in m.
* track_width: The track width messaured from the center points of both wheels in m.
* push_rod: The length of the push rod measured in m. Also needed for heave front.
* sprung_mass: The portion of the unsprung mass for one corner, inlcuding the wheel and tyre weight in kg.
* rim_offset: The wheel offset in m. If unsure or not needed, leave it out.
* toe_out: The length of the steering arm in m.
* static_chamber: The wheel's static camber in degrees.

Everything from this point on is also needed for heave front.

* spring_rate: The wheel rate stiffness of a single corner spring on the axle in N/m.
* progressive_spring_rate: The progressive wheel rate in N/m/m. If not applicable, set to 1 or leave out.
* bump_stop_spring_rate: The wheel rate of the packer_range, bumpstop_up and bumpstop_down in N/m.
* bump_stop_up: The vertical movement of the wheel until the bump rubber is impacted
* bump_stop_down: The wheel travel until it impacts the internal bump stopper of the damper in m.
* packer_range: The gap to the bumpstop the defined rod length point of the suspension in m. The formula is: suspension travel + intended gap to packer from the intended height.
* damper_wheel_rate_stiffness_slow_compression: The damper wheel rate stiffness in slow speed compression in N sec/m.
* damper_wheel_rate_stiffness_fast_compression: The damper wheel rate stiffness in slow speed compression in N sec/m.
* damper_wheel_threshold: The damper bump threshold of slow/fast in seconds.
* damper_wheel_rate_stiffness_slow_rebound: The damper wheel rate stiffness in slow speed compression in N sec/m.
* damper_wheel_rate_stiffness_fast_rebound: The damper wheel rate stiffness in slow speed compression in N sec/m.
* damper_wheel_rebound_threshold: The damper rebound threshold of slow/fast in seconds.

### tyres.csv

This file is another special case, since there can be multiple sets of tyres per car and a set can have different front and rear tyres. This means that each tyre set takes up two columns, making a single row with three sets of tyres look like this **name_of_value,value_front_tyre1,value_rear_tyre1,value_f_tyre2,value_r_tyre2,value_f_tyre3,value_r_tyre3**. 

* name: The name of the specified set of tyes (e.g. Wet, Dry, etc.).
* width: The width of the tyre in m. Technically only affects the graphics and not phyics, so it can also be left at 0.0.
* radius_tyre: The radius of the tyre in m.
* radius_rim: The radius of the rim in m.
* inertia: The angular inertia of the rim, tyre and brake disc together in kg\*m^2.
* damping_rate: The damping rate of the tyre in N/m/s.
* spring_rate: The spring rate of the tyres in N/m.
* speed_sensitivity: The meachanical and chemical speed sensitivity of the tire. When in doubt, use 0.002 as a standard value.
* relaxation_length: A delay function that describes how long it takes for the side loads to build up after the tyre is turned. This is needed because the slip angle is instantaneous. The unit is m.
* rolling_resistance: The constant component of the rolling resistance equation: rolling resistance force = (rolling_resistance + rr_velocity \* v^2) \* normal force / 1000.
* rr_velocity: See equation above
* slip_angle: The rolling resistance slip angle component.
* dcamber_0: Component used in formula: D\*(1.0 - (camberRAD\*DCAMBER_0 + camberRAD^2 \* DCAMBER_1)) , camberRAD=absolute value of camber in radians
* dcamber_1: See equation above
* friction_limit_angle: The optimal slip angle of the tyre at fz0
* cold_pressure: The cold (static) pressure of the tyre in psi.
* spring_increase_per_psi: The spring rate gain per one unit increase of the pressure in N/m.
* flex_increase_per_psi: The flex gain per one unit of pressure increase.
* rr_resistance_per_psi: The increase in rolling resistance per one unit of pressure increase. If unsure, leave at 1.0
* loss_footprint_pressure_rise: The loss of tyre footprint per increase of pressure of one unit in percentage (0-1).
* ideal_pressure: The optimal pressure for grip in psi.
* fz0: The reference load in N.
* use_load_lut: Can be either "True" or "False". If it is set to "True", the dx_ref and dy_ref values are not needed.

The following four values are specifically used as parameters in the formula-based load sensitivity calculations. The user can leave them out completely and use the tool's standard values for simplification or create corresponding luts as described in the lut section.

* ls_epxy: The lateral load sensitivity exponent.
* ls_expx: The longitudinal load sensitivity exponent.
* dx_ref: The longitudinal reference mu value at fz0.
* dy_ref: The lateral reference mu value at fz0.
* flex_gain: A value used in an undisclosed formula in the game. The only property that is known about it is, that the lateral force peaks at higher slip angles at increased loads when the flex value is bigger. Either leave it out to use the tool's standard value or play around with it (0-1).
* falloff_level: The lowest grip limit past the grip peak in percentage (e.g. 0.5  = 50% of peak)
* falloff_speed: The amount of time it takes to come to the falloff level. Either leave out to use standard value or include it and experiment. Integer values between 1 and 3 are recommended.
* surface_transfer: The speed at which the external sources heat the tyre tread touching the asphalt (0-1). Leave out to use standard value.
* patch_transfer: The speed at which the heat transfers from one tyre location to another (0-1). Leave out to use standard value.
* core_transfer: The speed at which the heat transfers from the tyre to the inner air and back (0-1). Leave out to use standard value.
* internal_core_transfer: The speed at which the rolling_resistance_temp transfers to the core (0-1). Leave out to use standard value
* friction_temp: The quantity of slip that is generated by lateral sliding becoming heat.
* rolling_resistance_temp: The heat generated by rolling driving straight in K.
* surface_rolling_temp: Same as rolling_resistance_temp but dedicated to surfaces.
* gamma_curve_slip: The gamma for the curve grain vs slip. A higher value means that the grain is more influenced by the slip. Leave out for standard value.
* grain_gain: How much the gain raises with slip and temperature difference in percentage (0-1). Used for: slipangle \* (1+gain%). Leave out for standard value.
* gamma_blistering_slip: The gamma for the curve blistering vs slip. A higher value means that the blistering is more influenced by the slip. Leave out for standard value.
* blistering_gain: How much the gain raises with slip and temperature difference in percentage (0-1). Leave out for standard value.
* cool_factor: The speed of surface cooling as a function of the square of the car speed

## luts

Certain parts of the car need a lut to be fully defined. The general structure of a lut is: 

KEY|VALUE 

KEY|VALUE 

KEY|VALUE 

... 

In the following, all needed luts will be defined.

### wings

For each non-movable wing four luts are needed, but they can also be empty. The names are:

* wing_\[name\]_AOA_CL.lut: Angle of Attack coefficient of lift lut. The keys are degrees and values are the coefficients.
* wing_\[name\]_GH_CL.lut: Height aero lift multiplier lut. The keys are degrees and the values are the multipliers.
* wing_\[name\]_AOA_CD.lut: Angle of Attack coefficient of drag lut. The keys are degrees and the values are the coefficients.
* wing_\[name\]_GH_CD.lut: Height aero drag multiplier lut. The keys are degrees and the values are the multipliers.

If the wing is movable, the following luts have to exist and be filled with the correct entries and two additional luts for the controller are needed.

* wing_ \[name\]_controller_brake.lut:  The keys are the brake percentage (0-1) and the values are the angle of the wing in degrees.
* wing_\[name\]_controller_speed.lut:  The keys are the speed in km/h and the values the angle of the wing in degrees.

### power.lut

For the engine power.lut is needed. This lut has the rpm as the keys and the torque response as the values.

### throttle.lut

This defines the throttle response curve of the car. This can also be adjusted in the game. The keys are the percentage the pedal is pressed down and the values are the actual throttle percentages. An example structure is: 0|0 10|30 20|50 ... 100|100

### tyres

Each tyre needs a lut that defines the wear curve. The name of the lut has to be \[name\]_\[front/rear\]_tyre.lut with the keys being the kilometers and the values being the amount of grip left in percent (0-1). Every tyre also needs a thermal performance curve lut, where the keys are temperature in K and the values are the grip percentages (0-1). These files should be named:

* tcurve_\[name\].lut

Another possible type of lut is the load sensitivity lut. If needed, then the luts:

* \[name\]_dycurve.lut
* \[name\]_dxcurve.lut

can be created and used. The keys are the load in N and the values the mu coefficients.

## STEP

The tool expects a folder called "step" to exist in the input folder. All the necessary step files of the car should be in this folder as they will be loaded and used in the GUI. The files can have both .step and .stp file endings.

## GUI

The GUI can be used and is requried to select the necessary parts of the suspension and the wings of the car. For more information on the process of selecting the different parts, refer to the usage documentation and the instructions in the tool itself.

### Suspension

Currently, the tool supports the Double Wishbone and McPherson Strut suspension types. In general, unless specifically a strut suspension is used, all types of suspensions can be simulated with the double wishbone suspension in AC. The tool allows the user to seperately select the front and rear suspensions, as these are required seperately by the game either way. 

### Wings

Since AC also requires the position of each of the wings, these will have to be selected in the GUI aswell. The tool assumes a front, body and rear wing to be present, so all of these have to selected to calculate their position.