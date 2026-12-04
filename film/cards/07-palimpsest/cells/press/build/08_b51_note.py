"""B51, one primitive enacted: a segment note built from a public catalogue description, with its citation. No holding was accessed; no film was viewed."""
import json, os
from common import *
note = dict(scion='B51 Academy Mouris Collection', primitive='segment note from public description (collection inventory and rights request NOT enacted)',
 evidence_boundary='Nothing from the Academy Film Archive (Caroline and Frank Mouris Collection) was accessed, requested or viewed. Frank Film was not viewed. The only source is the public catalogue text quoted below, fetched 2026-12-04 with a generic client.',
 citation=dict(holder='Library of Congress, National Film Preservation Board', document='Complete National Film Registry Listing, entry "Frank Film" (released 1973, inducted 1996)',
    url='https://www.loc.gov/programs/national-film-preservation-board/film-registry/complete-national-film-registry-listing/', fetched_as='?fo=json'),
 quotation='This animated short features two soundtracks: on one, Frank narrates an autobiography, on the other, he reads off a list of words beginning with the letter "f." Tying the two soundtracks together and influencing their subject matter is the animated collage of photos collected from magazines - all arranged by theme and each theme merging into the next. The brainchild of Frank and Caroline Mouris, with soundtrack by Tony Schwartz, the film won the Academy Award for Best Animated Short Film in 1974.',
 segments=[
  dict(seg='S1 sound', described='two simultaneous voice tracks: an autobiography and a list of words in f', timecodes='unknown (not viewed)', this_run='no voice at all; one foraged non-speech bed'),
  dict(seg='S2 image source', described='photos collected from magazines', timecodes='unknown', this_run='26 frames of educational and industrial films from one archive cache, plus one paper stock'),
  dict(seg='S3 ordering', described='arranged by theme, each theme merging into the next', timecodes='unknown', this_run='ordered by tone (mean grey and spread), not theme; subjects deliberately do not merge: neighbours differ in subject (panel v3); the date order was tried and abandoned (panel v1)'),
  dict(seg='S4 what ties it together', described='the collage ties the two soundtracks together', timecodes='unknown', this_run='a fixed black ring at one sheet position ties the pictures together; the pictures are confined to one disc and the rest of the sheet stays bare')],
 not_known_from_this_source=['frame counts, hold lengths, image density, whether images overlap or fill the frame', 'any shot or timecode', 'rights status of the film or its source magazines'],
 withdrawn_from_r0='r0 said Frank Film is "images accumulating and filling the frame", "colour magazine cut-outs of consumer goods" and that "density is the subject". The catalogue text supports only "photos collected from magazines"; the rest is withdrawn as unsupported.',
 evidence='structurally verified (the quotation matches the fetched text); everything about the film itself is unknown beyond it')
json.dump(note, open(os.path.join(CELL, 'state/b51_segment_note.json'), 'w'), indent=1); print('b51 note written')
