/* Group the complete imported bank by PDF subject, keeping the existing
 * Fluid Mechanics/Hydraulics and Surveying/General Civil combinations. Any
 * subject with more than 100 items is divided into two balanced tests. */
(function () {
  'use strict';

  var tests = window.NEC_SUBJECT_TESTS || {};
  var sectionGroups = {
    'Airport Engineering MCQs': ['airport-engineering', 'Airport Engineering'],
    'Applied Mechanics and Graphic Statics': ['applied-mechanics', 'Applied Mechanics & Graphic Statics'],
    'Building Materials and Construction MCQs': ['building-materials-construction', 'Building Materials & Construction'],
    'Construction Planning and Management': ['construction-planning-management', 'Construction Planning & Management'],
    'Design of Concrete Structures MCQs': ['design-concrete', 'Design of Concrete Structures'],
    'Design of Masonry Structures': ['design-masonry', 'Design of Masonry Structures'],
    'Design of Steel Structures MCQs': ['design-steel', 'Design of Steel Structures'],
    'Dock and Harbor Engineering': ['dock-harbor', 'Dock & Harbor Engineering'],
    'Elements of Remote Sensing': ['remote-sensing', 'Remote Sensing & GIS'],
    'Engineering Economy MCQs': ['engineering-economy', 'Engineering Economy'],
    'Environmental Engineering MCQs': ['environmental-engineering', 'Environmental Engineering'],
    'Fluid Mechanics MCQs': ['fluid-hydraulics', 'Fluid Mechanics & Hydraulics'],
    'Hydraulics and Fluid Mechanics MCQs': ['fluid-hydraulics', 'Fluid Mechanics & Hydraulics'],
    'Highway Engineering MCQs': ['highway-engineering', 'Highway Engineering'],
    'Irrigation, Water Resources Engineering and Hydrology': ['irrigation-water-resources', 'Irrigation, Water Resources & Hydrology'],
    'Railway Engineering': ['railway-engineering', 'Railway Engineering'],
    'RCC Structures Design': ['rcc-structures', 'RCC Structures Design'],
    'Soil Mechanics and Foundation Engineering MCQs': ['soil-foundation', 'Soil Mechanics & Foundation Engineering'],
    'Strength of Materials MCQs': ['strength-materials', 'Strength of Materials'],
    'Structural Analysis MCQs': ['structural-analysis', 'Structural Analysis'],
    'Structural Design Specifications MCQs': ['structural-design-specifications', 'Structural Design Specifications'],
    'Surveying MCQs': ['surveying-general-civil', 'Surveying & General Civil Engineering'],
    'Estimating and Costing MCQs': ['estimating-costing', 'Estimating & Costing']
  };

  var groups = Object.create(null);
  var sectionRegex = /·\s*([^·]+?)\s*·\s*question\s+\d+/i;
  var normalize = function (text) { return String(text || '').toLowerCase(); };

  function ensureGroup(slug, name) {
    if (!groups[slug]) groups[slug] = { slug: slug, name: name, questions: [] };
    return groups[slug];
  }

  function fallbackGroup(chapter, question) {
    var text = normalize(question.question);
    if (chapter === 'acie01') return ['surveying-general-civil', 'Surveying & General Civil Engineering'];
    if (chapter === 'acie02') return ['soil-foundation', 'Soil Mechanics & Foundation Engineering'];
    if (chapter === 'acie03') return ['fluid-hydraulics', 'Fluid Mechanics & Hydraulics'];
    if (chapter === 'acie04') {
      if (/influence line|stiffness|flexibility|indeterminate|slope deflection|muller|müller|structural analysis|degree of static/.test(text)) return ['structural-analysis', 'Structural Analysis'];
      if (/stress|strain|elastic|young|poisson|modulus|torsion|shear|bending|flexure|neutral axis|section modulus|column|buckling|deflection|principal/.test(text)) return ['strength-materials', 'Strength of Materials'];
      return ['applied-mechanics', 'Applied Mechanics & Graphic Statics'];
    }
    if (chapter === 'acie05') {
      if (/masonry|brick|mortar|block wall/.test(text)) return ['design-masonry', 'Design of Masonry Structures'];
      if (/steel|plate girder|rivet|bolt|weld|flange plate|sway bracing/.test(text)) return ['design-steel', 'Design of Steel Structures'];
      if (/specification|is\s*:\s*\d+|design code|standard detailing/.test(text)) return ['structural-design-specifications', 'Structural Design Specifications'];
      return ['design-concrete', 'Design of Concrete Structures'];
    }
    if (chapter === 'acie06') return ['environmental-engineering', 'Environmental Engineering'];
    if (chapter === 'acie07') return ['irrigation-water-resources', 'Irrigation, Water Resources & Hydrology'];
    if (chapter === 'acie08') return ['hydropower-engineering', 'Hydropower Engineering'];
    if (chapter === 'acie09') {
      if (/airport|runway|taxiway|aircraft|aerodrome/.test(text)) return ['airport-engineering', 'Airport Engineering'];
      if (/railway|rail |rails|track gauge|sleeper|crossing|turnout|creep/.test(text)) return ['railway-engineering', 'Railway Engineering'];
      return ['highway-engineering', 'Highway Engineering'];
    }
    if (chapter === 'aall10') {
      if (/interest|economic|economy|cash flow|present worth|future worth|annuit|depreciat|investment|rate of return|capitalized|salvage|discount|benefit.cost|payback|replacement|equivalent annual|profit|cost comparison/.test(text)) return ['engineering-economy', 'Engineering Economy'];
      return ['construction-planning-management', 'Construction Planning & Management'];
    }
    return ['surveying-general-civil', 'Surveying & General Civil Engineering'];
  }

  Object.keys(tests).forEach(function (chapter) {
    var subject = tests[chapter];
    (subject.questions || []).forEach(function (question) {
      var route = null;
      var match = question.pdfSource && question.pdfSource.match(sectionRegex);
      if (match && sectionGroups[match[1].trim()]) route = sectionGroups[match[1].trim()];
      if (!route) route = fallbackGroup(chapter, question);
      ensureGroup(route[0], route[1]).questions.push(question);
    });
  });

  var bank = Object.create(null);
  Object.keys(groups).sort(function (a, b) {
    return groups[a].name.localeCompare(groups[b].name);
  }).forEach(function (slug) {
    var group = groups[slug];
    var total = group.questions.length;
    var partCount = total > 100 ? 2 : 1;
    var firstPartLength = partCount === 2 ? Math.ceil(total / 2) : total;

    for (var part = 1; part <= partCount; part++) {
      var start = part === 1 ? 0 : firstPartLength;
      var end = part === 1 ? firstPartLength : total;
      var key = partCount === 2 ? slug + '-part-' + part : slug;
      var questions = group.questions.slice(start, end);
      var testName = partCount === 2 ? group.name + ' — Test ' + part : group.name;
      var label = partCount === 2 ? group.name + ' · Test ' + part + ' of 2' : group.name;
      bank[key] = {
        key: key,
        slug: slug,
        name: testName,
        chapter: label,
        details: partCount === 2
          ? 'Subject-wise practice · Test ' + part + ' of 2 · ' + questions.length + ' questions. The subject bank is divided into two balanced tests because it contains more than 100 questions.'
          : 'Subject-wise practice · ' + questions.length + ' questions.',
        topics: [group.name],
        questionCount: questions.length,
        totalSubjectQuestions: total,
        part: part,
        partCount: partCount,
        questions: questions
      };
    }
  });

  window.NEC_SUBJECT_BANKS = bank;
})();
