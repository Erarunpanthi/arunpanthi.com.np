/* Original short practice sets mapped to the chapter structure of the NEC ACiE syllabus. */
window.NEC_SUBJECT_TESTS = {
  acie01: {
    chapter: 'Chapter 1 · ACiE01',
    name: 'Basic Civil Engineering',
    syllabus: '/NEC-license-preparation/Syllabus#chapter-1-basic-civil-engineering',
    details: 'A short, syllabus-aligned practice set covering engineering materials, material testing, building technology, surveying and estimating.',
    topics: ['Engineering Materials', 'Standards & Material Tests', 'Building Technology', 'Surveying & Levelling', 'Estimating'],
    questions: [
      { question: 'The initial setting time specified for ordinary Portland cement should generally be not less than:', options: ['10 minutes', '30 minutes', '60 minutes', '10 hours'], correct: 1, explanation: 'The initial setting time of ordinary Portland cement is at least 30 minutes.' },
      { question: 'Which test is commonly used to assess the soundness of cement?', options: ['Le Chatelier test', 'Slump test', 'Los Angeles abrasion test', 'Proctor test'], correct: 0, explanation: 'The Le Chatelier apparatus is used to check expansion due to unsound constituents in cement.' },
      { question: 'In levelling, the difference between a backsight and a foresight gives:', options: ['The horizontal distance', 'The difference in elevation between the instrument points', 'The bearing of the line', 'The contour interval'], correct: 1, explanation: 'A backsight minus a foresight gives the rise or fall between the two staff positions.' },
      { question: 'The main purpose of a damp-proof course in a building is to:', options: ['Increase roof load capacity', 'Prevent rising damp from entering walls', 'Improve sound insulation', 'Provide lateral bracing'], correct: 1, explanation: 'A damp-proof course interrupts capillary movement of moisture into the building fabric.' },
      { question: 'A detailed estimate is primarily prepared to determine:', options: ['The project location', 'The quantities and probable cost of each work item', 'The contractor’s profit only', 'The building occupancy'], correct: 1, explanation: 'A detailed estimate measures work items and applies rates to establish the probable project cost.' }
    ]
  },
  acie02: {
    chapter: 'Chapter 2 · ACiE02',
    name: 'Soil Mechanics & Foundation Engineering',
    syllabus: '/NEC-license-preparation/Syllabus#chapter-2-soil-mechanics-foundation-engineering',
    details: 'Practice soil phase relationships, effective stress, seepage, shear strength and foundation capacity from ACiE02.',
    topics: ['Soil Properties & Laboratory Tests', 'Stresses & Seepage', 'Shear Strength', 'Foundation Bearing Capacity'],
    questions: [
      { question: 'For a saturated soil, the void ratio is equal to:', options: ['Water content × specific gravity of soil solids', 'Water content ÷ specific gravity of soil solids', 'Specific gravity ÷ water content', 'Porosity ÷ degree of saturation'], correct: 0, explanation: 'For saturated soil, S = 1 and w = e/Gs; therefore e = wGs.' },
      { question: 'Effective stress in saturated soil is given by:', options: ['Total stress + pore-water pressure', 'Pore-water pressure − total stress', 'Total stress − pore-water pressure', 'Total stress × pore-water pressure'], correct: 2, explanation: 'Terzaghi’s relation is σ′ = σ − u, where u is pore-water pressure.' },
      { question: 'Darcy’s law is applicable to flow through soil when the flow is:', options: ['Turbulent', 'Laminar', 'Unsteady and turbulent', 'Compressible'], correct: 1, explanation: 'Darcy’s law describes laminar seepage through saturated soil.' },
      { question: 'The liquid limit of a soil is the water content at the boundary between:', options: ['Solid and semi-solid states', 'Semi-solid and plastic states', 'Plastic and liquid states', 'Dry and saturated states'], correct: 2, explanation: 'The liquid limit marks the transition from the plastic state to the liquid state.' },
      { question: 'The primary purpose of a plate load test at a foundation site is to estimate:', options: ['Soil specific gravity', 'Bearing capacity and settlement response', 'Atterberg limits', 'Grain-size distribution'], correct: 1, explanation: 'A plate load test observes load-settlement behaviour to assess shallow foundation response.' }
    ]
  },
  acie03: {
    chapter: 'Chapter 3 · ACiE03',
    name: 'Basic Water Resources Engineering',
    syllabus: '/NEC-license-preparation/Syllabus#chapter-3-basic-water-resources-engineering',
    details: 'A focused set on fluid properties, hydrostatics, flow principles, pipe flow, open channels and hydrology.',
    topics: ['Fluid Properties', 'Hydrostatics', 'Hydro-dynamics', 'Pipe Flow', 'Open Channel Flow', 'Hydrology'],
    questions: [
      { question: 'The SI unit of kinematic viscosity is:', options: ['N·s/m²', 'm²/s', 'kg/m³', 'Pa/m'], correct: 1, explanation: 'Kinematic viscosity is dynamic viscosity divided by density, giving units of m²/s.' },
      { question: 'The hydrostatic pressure at a point in a liquid at rest depends on:', options: ['The shape of the container', 'The depth and specific weight of the liquid', 'The container width only', 'The liquid surface area only'], correct: 1, explanation: 'Gauge pressure at depth h is p = γh.' },
      { question: 'For steady incompressible flow, the continuity equation states that:', options: ['Pressure is constant everywhere', 'Discharge remains constant along a streamtube', 'Velocity is always constant', 'Energy is always lost'], correct: 1, explanation: 'Mass conservation gives A₁V₁ = A₂V₂ for steady incompressible flow.' },
      { question: 'Manning’s equation is most commonly used to estimate uniform flow in:', options: ['Closed pressure pipes only', 'Open channels', 'Compressors', 'Groundwater wells only'], correct: 1, explanation: 'Manning’s formula relates velocity to hydraulic radius, slope and roughness in open-channel flow.' },
      { question: 'A hydrograph is a plot of:', options: ['Rainfall intensity against area', 'River discharge against time', 'Evaporation against temperature', 'Infiltration against soil depth'], correct: 1, explanation: 'A hydrograph shows how stream discharge changes with time at a specified location.' }
    ]
  },
  acie04: {
    chapter: 'Chapter 4 · ACiE04',
    name: 'Structural Mechanics',
    syllabus: '/NEC-license-preparation/Syllabus#chapter-4-structural-mechanics',
    details: 'Review shear force and bending moment, stress-strain behaviour, columns and determinate structures.',
    topics: ['Shear Forces & Bending Moments', 'Stress & Strain', 'Flexure & Columns', 'Determinate Structures'],
    questions: [
      { question: 'For a beam, the rate of change of bending moment with respect to distance along the beam is equal to:', options: ['The shear force', 'The load intensity', 'The deflection', 'The flexural rigidity'], correct: 0, explanation: 'With the usual sign convention, dM/dx = V.' },
      { question: 'Within the linear elastic range, Hooke’s law is expressed as:', options: ['Stress = strain × Young’s modulus', 'Stress = load × area', 'Strain = stress × area', 'Modulus = stress × length'], correct: 0, explanation: 'For uniaxial elastic behaviour, σ = Eε.' },
      { question: 'A simply supported beam carrying a central point load P has a maximum bending moment of:', options: ['PL/2', 'PL/4', 'PL/8', 'P/L'], correct: 1, explanation: 'The support reactions are P/2, so the central moment is (P/2)(L/2) = PL/4.' },
      { question: 'Euler’s critical load for an ideal pin-ended column is proportional to:', options: ['The square of its effective length', 'The inverse square of its effective length', 'Its unsupported length', 'The inverse of its elastic modulus'], correct: 1, explanation: 'Pcr = π²EI/(Le)², so it varies inversely with the square of effective length.' },
      { question: 'A structure is statically determinate when its support reactions and internal forces can be found using:', options: ['Equilibrium equations alone', 'Compatibility equations alone', 'Material testing only', 'Deflection measurements only'], correct: 0, explanation: 'For a statically determinate structure, equilibrium equations are sufficient to solve the unknowns.' }
    ]
  },
  acie05: {
    chapter: 'Chapter 5 · ACiE05',
    name: 'Design of Structures',
    syllabus: '/NEC-license-preparation/Syllabus#chapter-5-design-of-structures',
    details: 'Practice load concepts, concrete technology, reinforced concrete behaviour and structural design fundamentals.',
    topics: ['Loads & Load Combinations', 'Concrete Technology', 'RCC Beams & Slabs', 'Columns & Foundations', 'Steel Structures'],
    questions: [
      { question: 'Which of the following is normally classified as a permanent load on a structure?', options: ['Self-weight of the structural members', 'A moving vehicle load', 'Construction equipment load', 'A temporary crowd load'], correct: 0, explanation: 'Dead load includes the permanent self-weight of structural and fixed components.' },
      { question: 'A lower water-cement ratio, when concrete is properly compacted and cured, generally produces:', options: ['Higher permeability', 'Higher strength and durability', 'No change in strength', 'A higher aggregate-cement ratio'], correct: 1, explanation: 'Reducing the water-cement ratio generally improves strength and reduces permeability, provided workability and curing are adequate.' },
      { question: 'In a typical singly reinforced concrete beam under sagging moment, the main tension reinforcement is placed near the:', options: ['Top face at midspan', 'Bottom face at midspan', 'Neutral axis', 'Centre of the web'], correct: 1, explanation: 'Sagging bending places the lower part of a simply supported beam in tension.' },
      { question: 'The principal function of stirrups in a reinforced concrete beam is to resist:', options: ['Shear and diagonal tension', 'Shrinkage of cement only', 'Axial compression only', 'Bearing pressure at supports only'], correct: 0, explanation: 'Stirrups provide shear reinforcement and help control diagonal cracking.' },
      { question: 'A bolted connection in a steel structure transfers load primarily through:', options: ['The colour of the bolt', 'Bolt shear/bearing or friction, according to its design', 'Concrete confinement', 'Thermal expansion only'], correct: 1, explanation: 'Depending on connection type, load transfer is by bolt shear and bearing or by friction in a preloaded joint.' }
    ]
  },
  acie06: {
    chapter: 'Chapter 6 · ACiE06',
    name: 'Water Supply, Sanitation & Environment',
    syllabus: '/NEC-license-preparation/Syllabus#chapter-6-water-supply-sanitation-environment',
    details: 'Test water quality and demand, treatment processes, distribution, wastewater treatment and environmental assessment basics.',
    topics: ['Water Quality & Demand', 'Distribution Systems', 'Water Treatment', 'Wastewater Treatment', 'Environmental Assessment'],
    questions: [
      { question: 'The main purpose of coagulation in conventional water treatment is to:', options: ['Remove dissolved oxygen', 'Destabilize fine colloidal particles so they can form flocs', 'Increase water hardness', 'Add fluoride'], correct: 1, explanation: 'Coagulants destabilize colloids, allowing aggregation into flocs that can settle or be filtered.' },
      { question: 'A service reservoir in a water distribution system helps primarily to:', options: ['Balance variations in demand and provide storage', 'Increase raw-water turbidity', 'Replace all transmission mains', 'Remove dissolved salts by itself'], correct: 0, explanation: 'Service reservoirs balance hourly demand, provide operational storage and can support emergency supply.' },
      { question: 'BOD is an indicator of the amount of:', options: ['Oxygen used by microorganisms to biodegrade organic matter', 'Chlorine in drinking water', 'Suspended sand in water', 'Hardness caused by calcium'], correct: 0, explanation: 'Biochemical oxygen demand measures oxygen consumed during biological decomposition of biodegradable matter.' },
      { question: 'The main purpose of disinfection of treated drinking water is to:', options: ['Remove all dissolved minerals', 'Destroy or inactivate disease-causing microorganisms', 'Increase alkalinity', 'Improve colour by sedimentation'], correct: 1, explanation: 'Disinfection reduces pathogenic microorganisms and helps protect public health.' },
      { question: 'A septic tank provides wastewater treatment mainly through:', options: ['Sedimentation and anaerobic digestion', 'Rapid sand filtration only', 'Reverse osmosis', 'Chlorination only'], correct: 0, explanation: 'Solids settle in the tank and undergo partial anaerobic digestion.' }
    ]
  },
  acie07: {
    chapter: 'Chapter 7 · ACiE07',
    name: 'Irrigation & Drainage',
    syllabus: '/NEC-license-preparation/Syllabus#chapter-7-irrigation-and-drainage',
    details: 'Practice irrigation water demand, canal design, diversion headworks, river training and drainage concepts.',
    topics: ['Water Demand & Duty', 'Canal Design', 'Diversion Headworks', 'River Training', 'Waterlogging & Drainage'],
    questions: [
      { question: 'Duty (D) and delta (Δ) are related to base period (B) by which expression when D is in hectares per cumec and B in days?', options: ['Δ = 8.64B/D metres', 'Δ = D/(8.64B) metres', 'Δ = 8.64D/B metres', 'Δ = B + D metres'], correct: 0, explanation: 'The standard relation is Δ = 8.64B/D.' },
      { question: 'A lined irrigation canal is generally provided to:', options: ['Increase seepage losses', 'Reduce seepage and improve conveyance efficiency', 'Encourage waterlogging', 'Increase sediment entry'], correct: 1, explanation: 'Canal lining reduces seepage and can improve flow efficiency and bank stability.' },
      { question: 'A diversion headwork across a river is constructed primarily to:', options: ['Raise the water level and divert water into an offtaking canal', 'Generate electricity in every case', 'Prevent all floods downstream', 'Store water for multiple years'], correct: 0, explanation: 'A diversion headwork raises the river level enough to divert the required supply into a canal.' },
      { question: 'Guide banks at a river crossing are provided mainly to:', options: ['Train and guide the river flow through the waterway', 'Measure crop yield', 'Increase canal seepage', 'Prevent evaporation from a reservoir'], correct: 0, explanation: 'Guide banks confine and direct river flow safely through the bridge or barrage waterway.' },
      { question: 'Waterlogging in irrigated land can be controlled most directly by:', options: ['Raising the groundwater table', 'Providing adequate surface or subsurface drainage', 'Increasing over-irrigation', 'Blocking field drains'], correct: 1, explanation: 'Drainage removes excess water and helps lower a shallow water table.' }
    ]
  },
  acie08: {
    chapter: 'Chapter 8 · ACiE08',
    name: 'Hydropower',
    syllabus: '/NEC-license-preparation/Syllabus#chapter-8-hydropower',
    details: 'Review project planning, power potential, run-of-river and storage schemes, conveyance structures and turbines.',
    topics: ['Project Planning', 'Power & Energy Potential', 'Headworks', 'Water Conveyance', 'Hydro-electric Machines'],
    questions: [
      { question: 'The approximate electrical power output of a hydropower plant is calculated using:', options: ['P = ρgQHη', 'P = Q/(ρgH)', 'P = ρQ/(gHη)', 'P = H/(ρgQη)'], correct: 0, explanation: 'Hydraulic power is ρgQH; multiplying by overall efficiency η gives output power.' },
      { question: 'A run-of-river hydropower scheme generally relies on:', options: ['A large seasonal storage reservoir only', 'River flow with limited storage and diversion works', 'Tidal range', 'Pumped groundwater'], correct: 1, explanation: 'Run-of-river schemes use river discharge and typically have limited pondage compared with storage projects.' },
      { question: 'A surge tank in a pressure waterway is used mainly to:', options: ['Reduce water hammer and regulate pressure fluctuations', 'Filter sediment from the river', 'Increase penstock corrosion', 'Measure rainfall'], correct: 0, explanation: 'A surge tank absorbs and moderates pressure changes caused by rapid load or flow changes.' },
      { question: 'A penstock conveys water under pressure from the:', options: ['Powerhouse to the tailrace', 'Forebay or surge tank to the turbine', 'River to the sediment basin only', 'Turbine runner to the generator'], correct: 1, explanation: 'The penstock carries pressurized water to the turbine inlet.' },
      { question: 'The turbine type commonly suited to medium-head hydropower sites is:', options: ['Francis turbine', 'Pelton turbine only', 'Propeller used as a pump only', 'Wind turbine'], correct: 0, explanation: 'Francis turbines are widely used for medium-head applications; selection depends on site head and discharge.' }
    ]
  },
  acie09: {
    chapter: 'Chapter 9 · ACiE09',
    name: 'Transportation',
    syllabus: '/NEC-license-preparation/Syllabus#chapter-9-transportation',
    details: 'Practice highway planning and geometric design, pavement materials, traffic engineering and road maintenance.',
    topics: ['Highway Planning & Survey', 'Geometric Design', 'Highway Materials', 'Traffic & Safety', 'Road Pavement'],
    questions: [
      { question: 'Stopping sight distance on a level road consists of:', options: ['Braking distance only', 'Reaction distance and braking distance', 'Overtaking distance only', 'Curve widening and reaction distance'], correct: 1, explanation: 'SSD is the distance travelled during perception-reaction time plus the braking distance.' },
      { question: 'The California Bearing Ratio (CBR) test is primarily used to assess:', options: ['Subgrade strength for pavement design', 'Bitumen flash point', 'Traffic volume', 'Concrete workability'], correct: 0, explanation: 'CBR provides an index of subgrade and pavement material strength for flexible pavement design.' },
      { question: 'Superelevation is provided on a horizontal road curve mainly to counteract:', options: ['Centrifugal effect on moving vehicles', 'Longitudinal shrinkage', 'Pavement temperature', 'Traffic noise'], correct: 0, explanation: 'The transverse slope helps balance the outward centrifugal effect as vehicles negotiate a curve.' },
      { question: 'Penetration testing of paving bitumen provides an indication of its:', options: ['Consistency or hardness', 'Aggregate gradation', 'Concrete setting time', 'Subgrade density'], correct: 0, explanation: 'Penetration measures how far a standard needle enters bitumen under prescribed conditions.' },
      { question: 'The main function of a road pavement is to:', options: ['Transfer wheel loads safely to the subgrade', 'Increase vehicle speed without limits', 'Eliminate the need for drainage', 'Prevent all road maintenance'], correct: 0, explanation: 'A pavement distributes traffic loads to the subgrade while providing a safe, durable riding surface.' }
    ]
  },
  aall10: {
    chapter: 'Chapter 10 · AALL10',
    name: 'Project Planning, Design & Implementation',
    syllabus: '/NEC-license-preparation/Syllabus#chapter-10-project-planning-design-implementation',
    details: 'An introductory test on engineering drawings, project economics, scheduling, management and professional practice.',
    topics: ['Engineering Drawings', 'Engineering Economics', 'Project Planning & Scheduling', 'Project Management', 'Professional Practice'],
    questions: [
      { question: 'In PERT, the expected duration for an activity with optimistic time a, most likely time m and pessimistic time b is:', options: ['(a + m + b)/3', '(a + 4m + b)/6', '(a + b)/2', '(4a + m + b)/6'], correct: 1, explanation: 'PERT uses the weighted estimate te = (a + 4m + b)/6.' },
      { question: 'The critical path in a project network is the path that:', options: ['Has the least number of activities', 'Determines the minimum project duration', 'Contains only zero-cost activities', 'Can always be delayed without affecting completion'], correct: 1, explanation: 'The critical path is the longest-duration path through the network and determines the minimum completion time.' },
      { question: 'If the net present value (NPV) of a project is positive at the chosen discount rate, it indicates that:', options: ['Discounted benefits exceed discounted costs', 'All project costs are zero', 'The project has no risk', 'The project duration is one year'], correct: 0, explanation: 'A positive NPV means the present value of expected benefits exceeds the present value of costs.' },
      { question: 'A north arrow on a civil engineering drawing is used to show:', options: ['The drawing scale', 'The orientation of the plan', 'The concrete grade', 'The benchmark elevation'], correct: 1, explanation: 'The north arrow communicates the plan’s geographic orientation.' },
      { question: 'The primary role of a professional engineering code of conduct is to:', options: ['Promote public safety, integrity and responsible professional practice', 'Replace technical standards', 'Guarantee that projects never fail', 'Set material prices'], correct: 0, explanation: 'Professional ethics guide engineers to protect the public and act with competence, honesty and accountability.' }
    ]
  }
};
