"""Real Civil Engineering MCQ questions sourced from testbook.com.

Each entry: (question_text, [4 options], correct_index)

Source: testbook.com/gate/civil-engineering-mcqs
These replace the previously generated technical civil engineering questions.
"""

TECH_STRUCTURAL = [
    (
        "Consider a beam AB that is fixed at both ends and carries a uniformly "
        "distributed load of intensity w per unit length run over its entire length. "
        "Due to some constructional defects, end B is now reduced to a simple support. "
        "What is the percentage increase in bending moment at A?\n",
        ["25", "50", "75", "100"],
        0,
    ),
    (
        "Suppose the value of the ordinates at the quarter span of the influence line "
        "diagram for the midspan bending moment of a simply supported beam is 0.5 m. If "
        "the span of the beam is doubled, what will be the ordinates at the midspan of "
        "the influence line?\n",
        ["2.0 m", "1.0 m", "0.5 m", "None of the above"],
        1,
    ),
    (
        "In the beam shown, if the displacement at C due to load W at B is 5 mm, what "
        "will be the displacement at B due to a load of 0.2 W at C?\n",
        ["1 mm", "2 mm", "5 mm", "25 mm"],
        0,
    ),
    (
        "What is the shape of a cable under the UDL load over the length of the cable?\n",
        ["Catenary", "Parabolic", "Triangular", "Polygonal"],
        1,
    ),
    (
        "What happens in a two hinged parabolic arch when the UDL is placed over the "
        "entire span of the arch?\n",
        ["An increase in temperature will decrease the horizontal thrust",
         "An increase in temperature will increase the bending moment",
         "An increase in temperature will increase the horizontal thrust",
         "It will give zero bending anywhere on the span"],
        3,
    ),
    (
        "Where does the neutral axis by WSM of the reinforced beam pass through?\n",
        ["Centre of gravity of the concrete section",
         "Centroid of the transformed section",
         "Centroid of the concrete section",
         "None of these"],
        1,
    ),
]

TECH_CONCRETE = [
    (
        "According to IS 456 – 2000, which of the following criteria is/are not valid "
        "for a column?\n",
        ["Minimum diameter of longitudinal bar is 12 mm",
         "The maximum compressive strain in concrete in axial compression is 0.002",
         "To find out load carrying capacity of column, grade of concrete, grade of "
         "steel, cross section area of column and diameter of longitudinal reinforcement "
         "are required",
         "For a circular column with lateral ties load carrying capacity is increased by 5%"],
        3,
    ),
    (
        "What is the purpose of reinforcement in prestressed concrete?\n",
        ["To provide adequate bond stress",
         "To resist tensile stresses",
         "To impart initial compressive stress in concrete",
         "All of the above"],
        2,
    ),
    (
        "If the loading on a prestressed rectangular beam is uniformly distributed, how "
        "should the tendon be provided?\n",
        ["Straight below centroidal axis",
         "Parabolic with convexity downward",
         "Parabolic with convexity upward",
         "Straight above centroidal axis"],
        1,
    ),
    (
        "A rectangular beam of width 250 mm has an effective depth of 317 mm. The "
        "concrete grade is M20, and the grade of reinforcing steel is Fe415. What is "
        "the moment capacity of the section due to concrete as per limit state method?\n",
        ["52.046 kNm", "69.395 kNm", "86.744 kNm", "104.093 kNm"],
        2,
    ),
    (
        "An unrestrained reinforced concrete slab of effective dimension 4.5 m x 6.0 m "
        "is simply supported on all four walls. It has to carry a characteristic live "
        "load of 10 kN/sq.m in addition to the dead load. Assuming M25 and Fe415, and "
        "the thickness of the slab being 200 mm and finishing load of 1 kN/sq.m, what "
        "should be the design load as per the limit state method?\n",
        ["16 kN/sq.m", "24 kN/sq.m", "20 kN/sq.m", "22 kN/sq.m"],
        3,
    ),
    (
        "If the area for maximum mid span moment is 205 sq.mm, what would be the area "
        "required for the corner reinforcement at both edges?\n",
        ["153.75 sq.mm", "205 sq.mm", "None of these", "41 sq.mm"],
        0,
    ),
    (
        "What increases the bond strength of concrete?\n",
        ["The quality of steel", "The tensile strength of the steel",
         "The grade of concrete", "Quality of concrete"],
        2,
    ),
]

TECH_SURVEYING = [
    (
        "Which one of the following methods gives the best estimate of population "
        "growth of a community with limited land area for future expansion?\n",
        ["Arithmetical increase method", "Geometrical increase method",
         "Incremental increase method", "Logistic method"],
        3,
    ),
]

TECH_HYDRAULICS = [
    (
        "When is double filtration used?\n",
        ["To increase the filtration capacity of slow sand filters",
         "To increase the filtration capacity of rapid sand filters",
         "For isolated colonies of a few houses",
         "For none of the above"],
        1,
    ),
    (
        "Where are manholes generally located?\n",
        ["At all changes of direction of sewer, at all changes of gradient of sewer, "
         "and at all junctions of different sewers",
         "At all changes of direction, all changes of gradient, all junctions, and "
         "when the diameter of sewer is lesser",
         "At all changes of gradient, all junctions, and when the diameter is lesser",
         "None of these"],
        0,
    ),
]

TECH_ENVIRONMENT = [
    (
        "What is the most expensive component of solid waste handling?\n",
        ["Collection", "Storage", "Treatment", "Separation"],
        0,
    ),
    (
        "If the maximum and minimum resultant forces of two forces acting on a particle "
        "are 40 kN and 10 kN, respectively, what could be the two forces in question?\n",
        ["25 kN and 15 kN", "20 kN and 20 kN", "20 kN and 10 kN", "20 kN and 5 kN"],
        0,
    ),
]

TECH_MANAGEMENT = [
    (
        "What does a Gantt chart indicate?\n",
        ["Comparison of actual progress with the scheduled progress",
         "Balance of work to be done",
         "Progressive costs of project",
         "Inventory costs"],
        0,
    ),
    (
        "Consider a part of a network between a bursting node and the next merging node "
        "with three parallel paths, each having only one activity. How many minimum "
        "required dummies will there be?\n",
        ["0", "1", "2", "3"],
        1,
    ),
    (
        "What is the probability distribution used to represent the completion time in "
        "PERT analysis?\n",
        ["Gamma distribution", "Normal distribution", "Beta distribution",
         "Log-normal distribution"],
        2,
    ),
    (
        "What happens whenever an activity has zero total float?\n",
        ["Free float of the activity must be zero, but independent float need not be "
         "zero",
         "Independent float need not be zero",
         "Free float and independent float both must be zero",
         "Free float and independent float both need not be zero"],
        2,
    ),
    (
        "What does a critical path network involve?\n",
        ["1 and 2", "2 and 3", "3 and 4", "1 and 3"],
        0,
    ),
    (
        "How does the direct cost generally behave?\n",
        ["Increases as time decreases", "Decreases as time decreases",
         "Is independent of time", "Varies erratically with time"],
        0,
    ),
]
