/* Group the complete imported bank by PDF subject, keeping the existing
 * Fluid Mechanics/Hydraulics and Surveying/General Civil combinations. Any
 * subject with more than 100 items is divided into two balanced tests. */
(function () {
  'use strict';

  var tests = window.NEC_SUBJECT_TESTS || {};
  var sectionGroups = {
    'Airport Engineering MCQs': ['transportation-engineering', 'Transportation Engineering'],
    'Applied Mechanics and Graphic Statics': ['applied-mechanics', 'Applied Mechanics & Graphic Statics'],
    'Building Materials and Construction MCQs': ['building-materials-construction', 'Building Materials & Construction'],
    'Construction Planning and Management': ['construction-planning-management', 'Construction Planning & Management'],
    'Design of Concrete Structures MCQs': ['design-concrete', 'Design of Concrete Structures'],
    'Design of Masonry Structures': ['design-masonry', 'Design of Masonry Structures'],
    'Design of Steel Structures MCQs': ['structural-design', 'Structural Design & Specifications'],
    'Dock and Harbor Engineering': ['irrigation-water-resources', 'Irrigation, Water Resources & Hydropower'],
    'Elements of Remote Sensing': ['surveying-general-civil', 'Surveying & General Civil Engineering'],
    'Engineering Economy MCQs': ['engineering-economy', 'Engineering Economy'],
    'Environmental Engineering MCQs': ['environmental-engineering', 'Water Supply, Sanitation & EIA'],
    'Fluid Mechanics MCQs': ['fluid-hydraulics', 'Fluid Mechanics & Hydraulics'],
    'Hydraulics and Fluid Mechanics MCQs': ['fluid-hydraulics', 'Fluid Mechanics & Hydraulics'],
    'Highway Engineering MCQs': ['transportation-engineering', 'Transportation Engineering'],
    'Irrigation, Water Resources Engineering and Hydrology': ['irrigation-water-resources', 'Irrigation, Water Resources & Hydropower'],
    'Railway Engineering': ['transportation-engineering', 'Transportation Engineering'],
    'RCC Structures Design': ['rcc-structures', 'RCC Structures Design'],
    'Soil Mechanics and Foundation Engineering MCQs': ['soil-foundation', 'Soil Mechanics & Foundation Engineering'],
    'Strength of Materials MCQs': ['strength-materials', 'Strength of Materials'],
    'Structural Analysis MCQs': ['structural-analysis', 'Structural Analysis'],
    'Structural Design Specifications MCQs': ['structural-design', 'Structural Design & Specifications'],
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
      if (/steel|plate girder|rivet|bolt|weld|flange plate|sway bracing|specification|is\s*:\s*\d+|design code|standard detailing/.test(text)) return ['structural-design', 'Structural Design & Specifications'];
      return ['design-concrete', 'Design of Concrete Structures'];
    }
    if (chapter === 'acie06') return ['environmental-engineering', 'Water Supply, Sanitation & EIA'];
    if (chapter === 'acie07' || chapter === 'acie08') return ['irrigation-water-resources', 'Irrigation, Water Resources & Hydropower'];
    if (chapter === 'acie09') return ['transportation-engineering', 'Transportation Engineering'];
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
          ? 'Test ' + part + ' of 2 · ' + questions.length + ' questions.'
          : questions.length + ' subject questions.',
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
