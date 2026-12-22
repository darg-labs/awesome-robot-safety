<p align="center"><img src="assets/banner.svg" alt="awesome-robot-safety: Open tools for making robots provably or measurably safe. Actions from a plan graph flow into a shield of rules; safe ones pass and an unsafe one is blocked." width="100%"></p>

# Awesome Robot Safety

**A curated list of open tools, benchmarks, guidance and papers for making robots and embodied agents provably or measurably safe.**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Links](https://github.com/darg-labs/awesome-robot-safety/actions/workflows/links.yml/badge.svg)](https://github.com/darg-labs/awesome-robot-safety/actions/workflows/links.yml)

[Contents](#contents) · [Disclosure](#disclosure) · [Contributing](#contributing) · [Suggest an entry](https://github.com/darg-labs/awesome-robot-safety/issues/new?template=new-entry.yml) · [Discussions](https://github.com/orgs/darg-labs/discussions) · [Data (CSV)](data/corpus.csv)

**Part of the Darg Labs physical-AI corpus.** The other six lists: [Robot foundation models](https://github.com/darg-labs/awesome-robot-foundation-models) · [Robot learning environments](https://github.com/darg-labs/awesome-robot-learning-environments) · [Spatial agent simulation](https://github.com/darg-labs/awesome-spatial-agent-simulation) · [Industrial AI](https://github.com/darg-labs/awesome-industrial-ai) · [Edge robot perception](https://github.com/darg-labs/awesome-edge-robot-perception) · [Warehouse simulation](https://github.com/darg-labs/awesome-warehouse-simulation).

A robot that learns, plans or takes instructions in natural language can do physical harm, so its behaviour needs checks that do not rely on the policy being right. **Safe reinforcement learning** trains policies under explicit cost constraints and measures how often they break them. **Control barrier functions** and **reachability analysis** compute sets of states a system must stay inside and filter commands that would leave them. **Neural-network verification** proves properties of learned controllers and perception models, and **runtime monitors** check temporal-logic specifications while the robot runs. **Symbolic and neurosymbolic planners** keep task plans inside a formal model of the world, including plans proposed by language models. Alongside these sit **guardrails and red-teaming benchmarks** for language-driven robots, **scenario-based testing** tools, **ROS 2 safety and security** packages, and openly readable **standards and guidance** for building an assurance case. This list collects open projects in each area.

Entries are ordered alphabetically within each section. Entries marked "(maintained by the list authors)" are disclosed in [Disclosure](#disclosure).

**Legend.** Notes in brackets at the end of an entry:

| Note | Meaning |
|---|---|
| *(maintained by the list authors)* | A Darg Labs project or list; see [Disclosure](#disclosure). |
| *(archived)* | The repository is read-only; it is kept as a reference work. |
| *no licence file* | The repository has no licence file, so reuse rights are unclear; ask the authors. |
| *requires ...* | The project needs proprietary software, such as MATLAB or a commercial solver, to run. |
| *other licence named* | Part of the project is under a licence that is not OSI-approved, such as the Llama 2 Community Licence. |

## Contents

- [Safe reinforcement learning libraries](#safe-reinforcement-learning-libraries)
- [Safe reinforcement learning benchmarks](#safe-reinforcement-learning-benchmarks)
- [Control barrier functions and safety filters](#control-barrier-functions-and-safety-filters)
- [Reachability analysis](#reachability-analysis)
- [Neural-network verification](#neural-network-verification)
- [Runtime monitoring and runtime assurance](#runtime-monitoring-and-runtime-assurance)
- [Formal specification, model checking and synthesis](#formal-specification-model-checking-and-synthesis)
- [Symbolic task and motion planning](#symbolic-task-and-motion-planning)
- [Language to formal specifications](#language-to-formal-specifications)
- [Guardrails and red-teaming for embodied agents](#guardrails-and-red-teaming-for-embodied-agents)
- [Scenario-based testing and falsification](#scenario-based-testing-and-falsification)
- [ROS 2 safety and security](#ros-2-safety-and-security)
- [Standards and guidance](#standards-and-guidance)
- [Papers](#papers)
- [Related lists](#related-lists)

## Safe reinforcement learning libraries

*Algorithms that train policies under explicit cost constraints.*

- [FSRL](https://github.com/liuzuxin/FSRL) - PyTorch library of online safe reinforcement-learning algorithms, such as PPO-Lagrangian, CVPO and SAC-Lagrangian, built on Tianshou.
- [OmniSafe](https://github.com/PKU-Alignment/omnisafe) - PyTorch framework of on-policy, off-policy, model-based and offline safe reinforcement-learning algorithms with shared training and evaluation tooling.
- [OSRL](https://github.com/liuzuxin/OSRL) - PyTorch implementations of offline safe reinforcement-learning algorithms, such as BCQ-Lagrangian, CPQ and the Constrained Decision Transformer, evaluated on DSRL.
- [Safe Policy Optimization](https://github.com/PKU-Alignment/Safe-Policy-Optimization) - Single-file implementations of safe reinforcement-learning algorithms with benchmark results on Safety-Gymnasium tasks.
- [SafeOpt](https://github.com/befelix/SafeOpt) - Python implementation of safe Bayesian optimisation, which tunes parameters while keeping each evaluated point above a safety threshold with high probability.
- [SafeVLA](https://github.com/PKU-Alignment/SafeVLA) - Constrained-learning method and code for aligning vision-language-action models with safety constraints during fine-tuning (parts under the Llama 2 Community Licence).

## Safe reinforcement learning benchmarks

*Environments that report a safety cost alongside the reward, so that constraint violations can be counted.*

- [AI Safety Gridworlds](https://github.com/google-deepmind/ai-safety-gridworlds) - Grid-world reinforcement-learning environments, each illustrating a safety property such as safe interruptibility, side effects or reward gaming (archived).
- [DSRL](https://github.com/liuzuxin/DSRL) - Datasets and environment wrappers for offline safe reinforcement learning across Safety-Gymnasium, Bullet-Safety-Gym and MetaDrive tasks.
- [MetaDrive](https://github.com/metadriverse/metadrive) - Driving simulator with procedurally generated maps, including environments that report a safety cost for crashes and leaving the road.
- [Safe Multi-Agent Isaac Gym](https://github.com/chauncygu/Safe-Multi-Agent-Isaac-Gym) - GPU-parallel Isaac Gym manipulation tasks with safety costs for safe multi-agent reinforcement learning.
- [Safe Multi-Agent MuJoCo](https://github.com/chauncygu/Safe-Multi-Agent-Mujoco) - Multi-agent MuJoCo locomotion tasks with added obstacles and cost signals for safe multi-agent reinforcement learning.
- [safe-control-gym](https://github.com/learnsyslab/safe-control-gym) - PyBullet cart-pole and quadrotor environments with symbolic dynamics, constraints and disturbances for comparing learning-based control and safe reinforcement learning.
- [Safety Gym](https://github.com/openai/safety-gym) - MuJoCo environments with robots, hazards and cost signals that set the pattern for later safe-exploration benchmarks (archived).
- [Safety-Gymnasium](https://github.com/PKU-Alignment/safety-gymnasium) - Gymnasium-based suite of single- and multi-agent safe reinforcement-learning tasks with cost signals, including vision-based navigation and manipulation.

## Control barrier functions and safety filters

*Tools that define a safe set and minimally change commands that would leave it.*

- [BarrierNet](https://github.com/Weixy21/BarrierNet) - Differentiable control-barrier-function layers that can be trained end to end inside neural-network controllers.
- [CBF-CLF-Helper](https://github.com/HybridRobotics/CBF-CLF-Helper) - MATLAB interface for designing controllers with control barrier functions and control Lyapunov functions for control-affine systems (no licence file).
- [CBFKit](https://github.com/bardhh/cbfkit) - JAX toolbox that wraps a CBF quadratic program around any nominal controller or learned policy, with robust and stochastic variants and MPPI planning.
- [cbfpy](https://github.com/StanfordASL/cbfpy) - Python and JAX library for writing control-barrier-function safety filters from a system model and a barrier definition.
- [FOSSIL](https://github.com/oxford-oxcav/fossil) - Tool that synthesises Lyapunov and barrier certificates for continuous-time systems with neural networks and checks them with an SMT solver.
- [GCBF+](https://github.com/MIT-REALM/gcbfplus) - JAX implementation of neural graph control barrier functions for collision avoidance in large multi-robot teams.
- [Lyapunov-stable Neural Control](https://github.com/Verified-Intelligence/Lyapunov_Stable_NN_Controllers) - Training and formal verification of neural-network controllers and observers with Lyapunov stability certificates.
- [neural_clbf](https://github.com/MIT-REALM/neural_clbf) - Toolkit for learning controllers together with robust control Lyapunov and barrier functions.

## Reachability analysis

*Tools that compute the states a system can reach, to show that it never enters an unsafe one.*

- [ClosedLoopReachability.jl](https://github.com/JuliaReach/ClosedLoopReachability.jl) - Julia package for reachability analysis of closed-loop systems with neural-network controllers.
- [CORA](https://github.com/TUMcps/CORA) - MATLAB toolbox for reachability analysis of continuous and hybrid systems, including neural-network controlled systems and conformance checking.
- [DeepReach](https://github.com/smlbansal/deepreach) - Code for computing high-dimensional Hamilton-Jacobi reachable sets by training neural networks on the reachability equation (no licence file).
- [dReal](https://github.com/dreal/dreal4) - SMT solver for nonlinear real arithmetic with transcendental functions, often used to check Lyapunov and barrier certificates.
- [Flow*](https://github.com/chenxin415/flowstar) - Taylor-model based reachability analysis tool for nonlinear continuous and hybrid systems.
- [hj_reachability](https://github.com/StanfordASL/hj_reachability) - JAX implementation of Hamilton-Jacobi reachability analysis on grids.
- [KeYmaera X](https://github.com/LS-Lab/KeYmaeraX-release) - Theorem prover for differential dynamic logic that proves safety properties of hybrid systems and generates verified runtime monitors.
- [OptimizedDP](https://github.com/SFU-MARS/optimized_dp) - Python toolbox for dynamic-programming based optimal control, including Hamilton-Jacobi-Isaacs reachability on grids.
- [ReachabilityAnalysis.jl](https://github.com/JuliaReach/ReachabilityAnalysis.jl) - Julia package for computing reachable sets of continuous and hybrid dynamical systems with set-based methods.
- [Verse](https://github.com/AutoVerse-ai/Verse-library) - Python library for modelling, simulating and computing reachable sets of scenarios with several interacting autonomous agents.

## Neural-network verification

*Verifiers that prove properties of trained networks, such as robustness or output bounds.*

- [alpha-beta-CROWN](https://github.com/Verified-Intelligence/alpha-beta-CROWN) - GPU-accelerated neural-network verifier based on bound propagation and branch and bound.
- [auto_LiRPA](https://github.com/Verified-Intelligence/auto_LiRPA) - PyTorch library that computes linear relaxation bounds for general computational graphs, used for verification and certified training.
- [ERAN](https://github.com/eth-sri/eran) - Neural-network robustness analyser based on abstract interpretation, supporting fully connected, convolutional and recurrent networks.
- [Marabou](https://github.com/NeuralNetworkVerification/Marabou) - SMT-based verifier that answers queries about properties of neural networks with piecewise-linear and other activations.
- [NeuralVerification.jl](https://github.com/sisl/NeuralVerification.jl) - Julia implementations of sound neural-network verification methods behind a common interface.
- [nnenum](https://github.com/stanleybak/nnenum) - Neural-network verification tool for ReLU networks that combines several levels of star-set abstraction.
- [NNV](https://github.com/verivital/nnv) - MATLAB toolbox for set-based verification of neural networks and neural-network control systems (requires MATLAB; no licence file).
- [Vehicle](https://github.com/vehicle-lang/vehicle) - Specification language and toolchain that compiles neural-network properties to verifiers, training losses and interactive theorem provers.
- [VNN-LIB](https://www.vnnlib.org/) - Standard format for neural-network verification benchmarks and properties, used by the VNN-COMP competition.

## Runtime monitoring and runtime assurance

*Monitors and shields that check a running system against a specification and intervene when it is broken.*

- [Copilot](https://github.com/Copilot-Language/copilot) - Stream-based runtime-verification language embedded in Haskell that generates constant-memory C monitors for hard real-time systems.
- [DAIDALUS](https://github.com/nasa/daidalus) - NASA reference implementation of detect-and-avoid alerting logic for unmanned aircraft, with formal specifications in PVS.
- [graith](https://github.com/darg-labs/graith) - Bundle format and command-line tool for robot skills that ships a policy with its haud shield rules and its evaluation receipts, refuses to run a bundle without the shield when the bundle requires it, and re-runs the receipted rule-violation evaluations (maintained by the list authors).
- [haud](https://github.com/darg-labs/haud) - Safety shield for any robot policy, including RL agents, language-model planners and VLAs, that checks each action against answer-set rules and blocks or replaces unsafe ones, as a Rust crate with Python bindings and a Gymnasium wrapper (maintained by the list authors).
- [HPL RV for ROS](https://github.com/HAROS-framework/hpl-rv-ros) - Tools for generating and deploying runtime monitors for ROS applications from properties written in the HAROS property language.
- [ICAROUS](https://github.com/nasa/icarous) - NASA software architecture for unmanned aircraft that combines mission software with formally verified modules for geofence conformance, detect and avoid, and recovery.
- [MoonLight](https://github.com/MoonLightSuite/moonlight) - Java tool for monitoring temporal, spatial and spatio-temporal properties of cyber-physical systems written in signal temporal logic and its spatial extension.
- [Ogma](https://github.com/nasa/ogma) - NASA tool that generates Copilot runtime monitors from requirements and packages them as NASA cFS applications, ROS nodes or F Prime components.
- [PolyCARP](https://github.com/nasa/PolyCARP) - Algorithms in Java, C++ and Python for polygon containment and collision checks, used for geofencing, with formal specifications in PVS.
- [R2U2](https://github.com/R2U2/r2u2) - Stream-based runtime-verification framework for mission-time linear temporal logic, aimed at systems with limited computing resources.
- [ROSMonitoring](https://github.com/autonomy-and-verification-uol/ROSMonitoring) - Runtime-verification framework for ROS and ROS 2 that intercepts topic messages and checks them against formal properties.
- [RTAMT](https://github.com/nickovic/rtamt) - Python library for offline and online monitoring of signal temporal logic specifications, with discrete- and dense-time semantics.
- [RTLola Interpreter](https://github.com/reactive-systems/RTLola-Interpreter) - Interpreter for the RTLola stream-based specification language for monitoring cyber-physical systems.

## Formal specification, model checking and synthesis

*Languages and tools for writing requirements formally and checking or synthesising controllers against them.*

- [BehaVerify](https://github.com/verivital/behaverify) - Tool that turns behaviour-tree specifications into nuXmv models for verification and generates Python and Haskell implementations.
- [CoCoSim](https://github.com/NASA-SW-VnV/CoCoSim) - Framework for formal analysis, test generation and code generation from Simulink and Stateflow models.
- [FRET](https://github.com/NASA-SW-VnV/fret) - NASA tool for writing requirements in structured natural language and formalising them into temporal logic for analysis and monitoring.
- [Kind 2](https://github.com/kind2-mc/kind2) - SMT-based model checker for safety properties of Lustre programs.
- [PRISM](https://github.com/prismmodelchecker/prism) - Probabilistic model checker for Markov chains, Markov decision processes and probabilistic timed automata.
- [RoboTool](https://robostar.cs.york.ac.uk/robotool/) - Eclipse-based tool for modelling robotic controllers in RoboChart and verifying them with model checkers.
- [Spot](https://spot.lre.epita.fr/) - C++ and Python library for linear temporal logic and omega-automata, used for translating LTL formulas and model checking.
- [stlpy](https://github.com/vincekurtz/stlpy) - Python library for synthesising control from signal temporal logic specifications with optimisation-based methods.
- [Storm](https://github.com/stormchecker/storm) - Probabilistic model checker for discrete- and continuous-time Markov models.
- [TuLiP](https://github.com/tulip-control/tulip-control) - Python toolbox for synthesising controllers for hybrid systems from temporal-logic specifications.

## Symbolic task and motion planning

*Planners and validators that keep task plans inside a formal model of the world.*

- [ASPRILO](https://github.com/potassco/asprilo) - Intralogistics benchmark suite for answer set programming, with an instance generator, solution checker and visualiser for multi-robot warehouse tasks.
- [clingo](https://github.com/potassco/clingo) - Answer set programming system that grounds and solves logic programs, used for planning and scheduling with hard constraints.
- [Fast Downward](https://github.com/aibasel/downward) - Domain-independent classical planning system for PDDL tasks with many search algorithms and heuristics.
- [PDDLGym](https://github.com/tomsilver/pddlgym) - Converts PDDL domains and problems into Gym environments for learning and planning research.
- [PDDLStream](https://github.com/caelan/pddlstream) - Planning framework that combines PDDL with sampling procedures for integrated task and motion planning.
- [PlanSys2](https://github.com/PlanSys2/ros2_planning_system) - PDDL-based planning system for ROS 2 that plans with external solvers and executes plans as behaviour trees.
- [ROSPlan](https://github.com/KCL-Planning/ROSPlan) - Framework for task planning and plan execution in ROS with PDDL planners.
- [rus](https://github.com/darg-labs/rus) - Rust robotics runtime in which a language model plans, learned policies act, and an answer-set world model solved with clingo checks plans and shields every step against hard rules (maintained by the list authors).
- [Unified Planning](https://github.com/aiplan4eu/unified-planning) - Python library for modelling planning problems once and solving them with many planning engines through a common interface.
- [VAL](https://github.com/KCL-Planning/VAL) - Plan validator that checks PDDL plans, including temporal and numeric plans, against their domain and problem.

## Language to formal specifications

*Code that turns natural-language instructions into temporal logic or PDDL that a planner or checker can use.*

- [AutoTAMP](https://github.com/yongchao98/AutoTAMP) - Code that translates natural-language robot tasks into signal temporal logic with a language model and plans with an STL planner (requires the commercial Gurobi solver).
- [Lang2LTL](https://github.com/h2r/Lang2LTL) - Modular system that grounds natural-language navigation commands into linear temporal logic using language models.
- [LLM+P](https://github.com/Cranial-XIX/llm-pddl) - Code for translating natural-language planning problems into PDDL with a language model and solving them with a classical planner (no licence file).
- [NL2LTL](https://github.com/IBM-Labs/nl2ltl) - Python interface that translates natural-language instructions into linear temporal logic formulas.
- [PlanBench](https://github.com/karthikv792/LLMs-Planning) - Benchmark and analysis code for evaluating language models on planning tasks, with plans checked by a validator.

## Guardrails and red-teaming for embodied agents

*Benchmarks, attacks and guardrails for robots driven by language and vision-language models.*

- [ASIMOV Benchmark](https://asimov-benchmark.github.io/) - Datasets for evaluating semantic safety of robot foundation models, including undesirable-situation and constitution-alignment questions.
- [BadRobot](https://github.com/Rookie143/BadRobot) - Benchmark of malicious queries and jailbreak attacks for evaluating language-model controlled robots (no licence file).
- [EARBench](https://github.com/zihao-ai/EARBench) - Framework for evaluating the physical-risk awareness of foundation-model based embodied agents during task planning.
- [garak](https://github.com/NVIDIA/garak) - Scanner that probes language models for failure modes such as prompt injection, jailbreaks and data leakage; general purpose, not robot specific.
- [IS-Bench](https://github.com/AI45Lab/IS-Bench) - Benchmark of household tasks in OmniGibson for evaluating the interactive safety of vision-language model driven agents (no licence file).
- [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) - Toolkit for adding programmable input, output and dialogue rails to applications built on language models; general purpose, not robot specific.
- [RoboGuard](https://github.com/KumarRobotics/RoboGuard) - Guardrail for language-model enabled robots that turns safety rules into temporal-logic constraints for the current scene and checks proposed plans against them before execution.
- [SafeAgentBench](https://github.com/shengyin1224/SafeAgentBench) - Benchmark for safe task planning by embodied language-model agents, with hazardous tasks in an interactive simulator (no licence file).
- [VLATest](https://github.com/ma-labo/VLATest) - Testing framework that generates manipulation scenes to evaluate the robustness of vision-language-action models.

## Scenario-based testing and falsification

*Tools that search for scenarios in which a system breaks its requirements.*

- [Breach](https://github.com/decyphir/breach) - MATLAB toolbox for simulation-based design and falsification of cyber-physical systems against signal temporal logic requirements.
- [PSY-TaLiRo](https://github.com/cpslab-asu/psy-taliro) - Python toolbox for search-based test generation and falsification of cyber-physical systems against temporal-logic requirements.
- [RoboFuzz](https://github.com/sslab-gatech/RoboFuzz) - Fuzzing framework for ROS 2 and ROS 2 based robots that checks developer-defined correctness properties.
- [Scenario Runner](https://github.com/carla-simulator/scenario_runner) - Engine for defining and executing traffic scenarios in the CARLA simulator, including OpenSCENARIO support.
- [Scenic](https://github.com/Scenic-Foundation/Scenic) - Probabilistic programming language and compiler for describing and sampling environments and scenarios of cyber-physical systems in simulators.
- [VerifAI](https://github.com/BerkeleyLearnVerify/VerifAI) - Toolkit for falsification, fuzz testing and parameter synthesis of systems with machine-learning components, used with Scenic.

## ROS 2 safety and security

*Packages and frameworks for safer and more secure ROS-based robots.*

- [HAROS](https://github.com/git-afsantos/haros) - Framework for static analysis, model extraction and property checking of ROS 1 applications.
- [Nav2 Collision Monitor](https://github.com/ros-navigation/navigation2/tree/main/nav2_collision_monitor) - Nav2 node that watches sensor data in configurable zones around a robot and slows or stops it before an imminent collision.
- [Robot Security Framework](https://github.com/aliasrobotics/RSF) - Methodology for carrying out security assessments of robots across physical, network, firmware and application layers.
- [Robot Vulnerability Database](https://github.com/aliasrobotics/RVD) - Database of robot vulnerabilities and bugs, rated with the Robot Vulnerability Scoring System.
- [safety_limiter](https://github.com/at-wat/neonavigation/tree/master/safety_limiter) - ROS node in the neonavigation stack that limits vehicle velocity to avoid predicted collisions with nearby obstacles.
- [software_watchdogs](https://github.com/ros-safety/software_watchdogs) - ROS 2 library of heartbeat-based watchdogs built on DDS quality-of-service policies and lifecycle nodes.
- [SROS2](https://github.com/ros2/sros2) - Tools for generating and distributing keys, certificates and access-control policies for ROS 2 security.

## Standards and guidance

*Openly readable methodologies and frameworks for building an assurance case.*

- [AMLAS](https://www.york.ac.uk/assuring-autonomy/guidance/amlas/) - Methodology from the University of York for building a safety case for machine-learning components in autonomous systems.
- [Goal Structuring Notation Community Standard](https://scsc.uk/gsn) - Freely available standard for the graphical notation commonly used to present safety and assurance cases.
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) - Voluntary framework from the US National Institute of Standards and Technology for managing risks of AI systems.
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) - List of common security risks in applications built on language models, including prompt injection and excessive agency.
- [ROS 2 Robotic Systems Threat Model](https://design.ros2.org/articles/ros2_threat_model.html) - ROS 2 design article that models threats to ROS 2 based robots and the mitigations available.
- [ROS 2 Security tutorials](https://docs.ros.org/en/rolling/Tutorials/Advanced/Security/Introducing-ros2-security.html) - Official ROS 2 documentation on enabling DDS security, keystores and access control.
- [SACE](https://www.york.ac.uk/assuring-autonomy/guidance/sace/) - Guidance from the University of York on safety assurance of autonomous systems operating in complex environments.

## Papers

*Papers behind the main methods, tools and benchmarks on this list.*

- [A Review of Safe Reinforcement Learning: Methods, Theory and Applications](https://arxiv.org/abs/2205.10330) - Survey of safe reinforcement-learning methods, theory, benchmarks and applications.
- [Beta-CROWN: Efficient Bound Propagation with Per-neuron Split Constraints for Complete and Incomplete Neural Network Robustness Verification](https://arxiv.org/abs/2103.06624) - Paper describing the bound-propagation method behind alpha-beta-CROWN.
- [Concrete Problems in AI Safety](https://arxiv.org/abs/1606.06565) - Paper setting out practical research problems on accident risk in machine-learning systems, such as side effects and safe exploration.
- [Constrained Policy Optimization](https://arxiv.org/abs/1705.10528) - Paper introducing a trust-region policy-search method with near-constraint satisfaction at each update.
- [Control Barrier Functions: Theory and Applications](https://arxiv.org/abs/1903.11199) - Tutorial overview of control barrier functions and their use in safety-critical control.
- [Formal Specification and Verification of Autonomous Robotic Systems: A Survey](https://arxiv.org/abs/1807.00048) - Survey of formal specification and verification approaches for autonomous robots.
- [Generating Robot Constitutions & Benchmarks for Semantic Safety](https://arxiv.org/abs/2503.08663) - Paper introducing the ASIMOV benchmark and generated constitutions for semantic safety of robot foundation models.
- [Hamilton-Jacobi Reachability: A Brief Overview and Recent Advances](https://arxiv.org/abs/1709.07523) - Overview of Hamilton-Jacobi reachability analysis for safety verification and control.
- [Integrated Task and Motion Planning](https://arxiv.org/abs/2010.01083) - Survey of methods that combine symbolic task planning with continuous motion planning.
- [Jailbreaking LLM-Controlled Robots](https://arxiv.org/abs/2410.13691) - Paper showing jailbreak attacks that make language-model controlled robots take harmful physical actions.
- [LLM+P: Empowering Large Language Models with Optimal Planning Proficiency](https://arxiv.org/abs/2304.11477) - Paper on translating natural-language problems into PDDL for classical planners.
- [Reluplex: An Efficient SMT Solver for Verifying Deep Neural Networks](https://arxiv.org/abs/1702.01135) - Paper on an SMT-based procedure for verifying ReLU networks, the predecessor of Marabou.
- [Safe Learning in Robotics: From Learning-Based Control to Safe Reinforcement Learning](https://arxiv.org/abs/2108.06266) - Survey connecting safe learning-based control and safe reinforcement learning for robots.
- [Safe Reinforcement Learning via Shielding](https://arxiv.org/abs/1708.08611) - Paper introducing shields synthesised from temporal-logic specifications that block unsafe actions of a learning agent.
- [Safety Guardrails for LLM-Enabled Robots](https://arxiv.org/abs/2503.07885) - Paper describing RoboGuard, a two-stage guardrail for language-model enabled robots.

## Related lists

*Other curated lists that overlap with this one.*

- [Awesome Embodied AI Safety (Rookie143)](https://github.com/Rookie143/Awesome-Embodied-AI-Safety) - Papers on the safety and security of embodied AI.
- [Awesome Embodied AI Safety (x-zheng16)](https://github.com/x-zheng16/Awesome-Embodied-AI-Safety) - Papers on risks, attacks and defences for embodied AI, organised by a survey taxonomy.
- [Awesome LLM Robotics](https://github.com/GT-RIPL/Awesome-LLM-Robotics) - Papers and code using large language and multimodal models for robotics and reinforcement learning.
- [Awesome NN Formal Verification](https://github.com/giovanni-norbedo/awesome-nn-formal-verification) - Tools, benchmarks and papers on formal verification of neural networks.
- [Awesome VLA Attacks](https://github.com/jonastbrg/awesome-vla-attacks) - Adversarial attacks, jailbreaks and safety research for vision-language-action models.
- [Awesome Warehouse Simulation](https://github.com/darg-labs/awesome-warehouse-simulation) - Warehouse and fulfilment simulators, multi-robot path finding, fleet control and benchmarks (maintained by the list authors).
- [Safe Reinforcement Learning Baselines](https://github.com/chauncygu/Safe-Reinforcement-Learning-Baselines) - Collection of safe reinforcement-learning baselines, environments and surveys.

## Disclosure

Darg Labs maintains this list and the six other lists in its physical-AI corpus, linked at the top. Entries marked "(maintained by the list authors)" are Darg Labs work: [graith](https://github.com/darg-labs/graith) and [haud](https://github.com/darg-labs/haud), under Runtime monitoring and runtime assurance, [rus](https://github.com/darg-labs/rus), under Symbolic task and motion planning, and the sibling list Awesome Warehouse Simulation, under Related lists. They are held to the same inclusion criteria as every other entry and are not given priority in ordering.

## Contributing

Contributions are welcome. Please read the [contribution guidelines](CONTRIBUTING.md) first. To suggest an entry without a pull request, use the [New entry form](https://github.com/darg-labs/awesome-robot-safety/issues/new?template=new-entry.yml). Review and curation tasks that need no code are labelled [good first issue](https://github.com/darg-labs/awesome-robot-safety/issues?q=is%3Aopen+label%3A%22good+first+issue%22) and are on the [Darg Labs roadmap](https://github.com/orgs/darg-labs/projects/1). Questions and ideas are welcome in [Darg Labs Discussions](https://github.com/orgs/darg-labs/discussions), where the [track threads](https://github.com/orgs/darg-labs/discussions/9) group contributor paths by topic.

## License

[![CC0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/cc-zero.svg)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the contributors have waived all copyright and related rights to this list under [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/). Linked projects keep their own licences.

---

<sub>A Darg Labs list · Scotland, UK · <a href="https://github.com/darg-labs">github.com/darg-labs</a> · part of the Darg Labs physical-AI corpus</sub>
