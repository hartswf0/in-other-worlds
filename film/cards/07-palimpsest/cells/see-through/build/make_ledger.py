"""Authors ledger.json: the only place scene parameters are written down."""
import json,os,hashlib
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CARD=os.path.dirname(os.path.dirname(CELL))
L='/home/user/hartswf0/cineosis-lab/lab/clips/'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
LIC="Rights as listed by movingimagearchive.com (largely public domain); not independently verified"
photo=L+'64a0a6c1-363f-5b3b-8c64-641a9ffc9dff.mp4'; cmd=L+'b3ef2f32-ea89-5744-8940-c804848c95e0.mp4'; tr=L+'45ace48f-9af9-53bf-97d5-2abb14585282.mp4'
base=os.path.join(CARD,'cells/lift/state/strata.json')
ring_c=[1559,1507]; ring_aspect=(1598.2-1415.9)/(1807.1-1311.1)
miss=json.load(open(os.path.join(CARD,'state/miss.json')))['miss_source_px']*29.176470588235293
import math
u=(31/math.hypot(31,8),8/math.hypot(31,8)); pool_c=[round(ring_c[0]-miss*u[0],1),round(ring_c[1]-miss*u[1],1)]
MAN=list(range(302,335)); CASE=list(range(339,367)); XR=list(range(410,434))
canvas_o=[900,1000]; canvas_s=[1300,1000]
led={"cell":"see-through","frames":[840,1079],"schema":"ledger/see-through/1",
"foraged":[
 {"id":"64a0a6c1-363f-5b3b-8c64-641a9ffc9dff","title":"Photography (1946)","year":1946,"author":"via movingimagearchive.com","license":LIC,"source_url":"https://www.movingimagearchive.com/sources/photography-bfe29208?clip=64a0a6c1-363f-5b3b-8c64-641a9ffc9dff","start":34.968,"end":52.453,"local_path":photo,"sha256":sha(photo),"what_it_shows":"a man in a pale coat at a control desk who leans in and turns to look (clip frames 302-334); a painted mummy case in its box (339-366); a slow dissolve (about 368-409); the X-ray of the same case in the same position (410-433)","used_as":"picture only: operator cut-outs, case cut-outs, X-ray cut-outs. Its sound (index kind: speech) is not used."},
 {"id":"b3ef2f32-ea89-5744-8940-c804848c95e0","title":"Command Performance (1942)","year":1942,"author":"via movingimagearchive.com","license":LIC,"source_url":"https://www.movingimagearchive.com/sources/command-performance-66691535?clip=b3ef2f32-ea89-5744-8940-c804848c95e0","start":103.003,"end":120.954,"local_path":cmd,"sha256":sha(cmd),"what_it_shows":"lacquer poured from a beaker spreading into a round pool","used_as":"clip frame 170: the pool matte (last frame in which the whole pool is inside the picture). Sound 0-10 s: room bed, unprocessed."},
 {"id":"45ace48f-9af9-53bf-97d5-2abb14585282","title":"Hotel and Restaurant Workers (year not given by the archive)","year":None,"author":"via movingimagearchive.com","license":LIC,"source_url":"https://www.movingimagearchive.com/sources/hotel-and-restaurant-workers-ca5dd410?clip=45ace48f-9af9-53bf-97d5-2abb14585282","start":452.252,"end":455.556,"local_path":tr,"sha256":sha(tr),"what_it_shows":"unknown (sound only used; index kind: sound)","used_as":"short transients cut at measured onsets, placed on the two hard cuts (see sound.json)"},
 {"id":"lift-strata","title":"cells/lift/state/strata.json (cell lift's stratigraphic register: ring 1 and wheel contour from POTTERY, ca. 1926)","year":2026,"author":"cell lift","license":"project state","source_url":"cells/lift/state/strata.json","local_path":base,"sha256":sha(base),"what_it_shows":"contexts C0-C3 in sheet coordinates","used_as":"the record that is looked through"}],
"handmade":[
 {"id":"paper","what":"paper sheet","how":"flat fill (249,241,230) in code"},
 {"id":"ochre-stock","what":"ochre cover stock","how":"flat (188,136,46) plus a seeded gaussian mottle of +-3 levels fixed in sheet coordinates (numpy RandomState 7). Stand-in for cell cover's paper stock, which had not been delivered when this cell was built."},
 {"id":"lines","what":"black lines","how":"cv2.line along the stored contour_sheet polylines of C3_ring1 and C1_wheel_contour (cell lift), (29,22,7), 9 sheet px scaled by the camera; nothing drawn that is not a stored context"},
 {"id":"timing","what":"shot order, holds, reveal schedule","how":"the 'render' step params below"}],
"derivation":[
 {"id":"d1","op":"extract","parents":["64a0a6c1-363f-5b3b-8c64-641a9ffc9dff"],"outputs":["photo/*.png"],"params":{"clip":photo,"sha256":sha(photo),"out":"photo"}},
 {"id":"d2","op":"extract","parents":["b3ef2f32-ea89-5744-8940-c804848c95e0"],"outputs":["cmd/*.png"],"params":{"clip":cmd,"sha256":sha(cmd),"out":"cmd"}},
 {"id":"d3","op":"man_cut","parents":["d1"],"outputs":["man/*.png"],"params":{"src":"photo","out":"man","frames":MAN,"matte":dict(wall_lo=95,wall_hi=215,grad_max=38,seed_rows=4,left_guard=45,grow=3,dark_max=70,machine_x=170,chair_y=45,chair_w=30,hole_max=1500),"method":"threshold-and-flood matte (wall-grey smooth region connected to the top edge removed; dark chair block removed), cv2 only; no SAM, GrabCut tried and rejected (see proof.md)"}},
 {"id":"d4","op":"panel_cut","parents":["d1"],"outputs":["case/*.png","case_matte.png"],"params":{"src":"photo","out":"case","matte_out":"case_matte.png","matte_frames":CASE,"frames":CASE+XR,"search_box":[100,0,216,222],"level":70,"close":15,"hull":True,"method":"one matte from the median of the case frames; the SAME matte cuts the X-ray frames"}},
 {"id":"d5","op":"pool_matte","parents":["d2","lift-strata"],"outputs":["pool_src.png","pool_sheet.png","pool_meta.json"],"params":{"src":"cmd","frame":170,"out_src":"pool_src.png","out_sheet":"pool_sheet.png","out_meta":"pool_meta.json","half_width_sheet":248,"squash_y":round(ring_aspect/(181/303.),4),"centre_sheet":pool_c,"canvas_origin":canvas_o,"canvas_size":canvas_s,"edge_blur":3,"note":"stage contract: pool half-width = ring-1 half-width 248; one affine squash bringing the pool's measured aspect (181/303) to ring 1's (0.3675); centre = ring-1 centre minus the measured miss (state/miss.json 0.75 source px x 29.18 = %.1f sheet px) along the card direction (31,8)"%miss}},
 {"id":"d6","op":"strata_append","parents":["lift-strata","d5"],"outputs":["strata.json"],"params":{"base":base,"base_sha256":sha(base),"out":"strata.json",
   "add_contexts":[
    {"id":"C4_pool","type":"deposit/cover","what":"ochre cover cut to the pool matte of Command Performance (1942) clip frame 170","provisional":"laid down on the sheet by cell cover (screen frames 576-839); that cell had not delivered when this was built, so this cell measured the matte itself by the stage contract. If cell cover's matte differs, rerun with it: nothing else changes.","centre_sheet":pool_c,"half_width_sheet":248,"matte":"pool_sheet.png (canvas origin %s)"%canvas_o,"first_screen_frame":576,"evidence":"measured"},
    {"id":"C5_operator","type":"deposit/temporary","what":"operator and desk cut-outs, Photography (1946) clip frames 302-334","first_screen_frame":840,"last_screen_frame":905,"sheet_window":"screen-registered medium shot off the worked area; touches no earlier context","evidence":"structurally verified"},
    {"id":"C6_case","type":"deposit/temporary","what":"painted mummy case in its box, clip frames 339-366","first_screen_frame":906,"last_screen_frame":941,"evidence":"structurally verified"},
    {"id":"C7_xray","type":"deposit/temporary","what":"X-ray of the same case, clip frames 410-433, cut with the case matte","first_screen_frame":942,"last_screen_frame":971,"evidence":"structurally verified"},
    {"id":"C8_ring1_through_cover","type":"exposure","what":"the part of C3_ring1 inside the C4_pool matte, drawn again in full black over the cover; no new geometry","first_screen_frame":984,"complete_screen_frame":1016,"evidence":"structurally verified"}],
   "add_relations":[
    {"id":"R6","later":"C4_pool","earlier":"C0_sheet","relation":"over","status":"observed","basis":"ochre pixels replace paper pixels inside the matte"},
    {"id":"R7","later":"C4_pool","earlier":"C3_ring1","relation":"over","status":"observed","basis":"in screen frames 972-983 the ring-1 line is absent inside the pool matte and present outside it (measured in proof)"},
    {"id":"R8","later":"C4_pool","earlier":"C1_wheel_contour","relation":"after","status":"inferred","basis":"the pour comes later in screen time; the wheel contour passes nowhere under the pool (0 px), so no superposition is observable"},
    {"id":"R9","a":"C1_wheel_contour","b":"C3_ring1","later":None,"earlier":None,"relation":"crossing_order","status":"uncertain","basis":"the card shows rings A and B crossing with neither line over the other. In the oblique bench geometry of cells 1-4 the two stored contours do not intersect (nearest approach measured in proof); they cross only after cell 5's plan homography and rescale of ring A. Both stackings stay open; the renderer draws all lines in one pass in one colour so no order exists in the picture."},
    {"id":"R10","later":"C8_ring1_through_cover","earlier":"C4_pool","relation":"over","status":"staged","basis":"the film draws the recorded line above the cover; this is the film's act, not an observation of the 1926 or 1942 scenes"},
    {"id":"R11","later":"C8_ring1_through_cover","earlier":"C3_ring1","relation":"derived_from/after","status":"observed","basis":"C8 pixels are C3's contour clipped to the C4 matte (IoU in proof)"}],
   "add_parents":{"C4_pool":["C0_sheet"],"C5_operator":[],"C6_case":[],"C7_xray":["C6_case"],"C8_ring1_through_cover":["C3_ring1","C4_pool"]}}},
 {"id":"d7","op":"query_beneath","parents":["d6","d5"],"outputs":["query.json","query_C3_ring1.npy"],"params":{"strata":"strata.json","cover":"C4_pool","cover_matte":"pool_sheet.png","canvas_origin":canvas_o,"out":"query"}},
 {"id":"d8","op":"render","parents":["d3","d4","d5","d6","d7","paper","ochre-stock","lines","timing"],"outputs":["frames/0840-1079.png"],"params":{"size":960,"paper_rgb":[249,241,230],"black_rgb":[29,22,7],"strata":"strata.json","cover_matte":"pool_sheet.png","canvas_origin":canvas_o,"query":"query","line_sheet_px":9,"out":"frames","log":"render_log.json",
   "stock":{"rgb":[188,136,46],"seed":7,"mottle_sigma":6,"mottle_amp":3},
   "shots":[
    {"id":"operator","kind":"cutout","first":840,"frames":66,"layer":"man","src_frames":MAN,"timing":"twos","hold":2,"scale":3.0,"x":0,"y":120},
    {"id":"case","kind":"cutout","first":906,"frames":36,"layer":"case","src_frames":CASE,"timing":"stretch","crop":[96,0,222,226],"scale":4.2,"x":215,"y":5},
    {"id":"xray","kind":"cutout","first":942,"frames":30,"layer":"case","src_frames":XR,"timing":"stretch","crop":[96,0,222,226],"scale":4.2,"x":215,"y":5},
    {"id":"through-tight","kind":"sheet","first":972,"frames":56,"window":[1200,1300,400],"lines":["C3_ring1","C1_wheel_contour"],"reveal_start":12,"reveal_frames":32},
    {"id":"through-medium","kind":"sheet","first":1028,"frames":24,"window":[1218,1175,660],"lines":["C3_ring1","C1_wheel_contour"],"reveal_start":-1000,"reveal_frames":1},
    {"id":"through-wide","kind":"sheet","first":1052,"frames":28,"window":[1050,800,1000],"lines":["C3_ring1","C1_wheel_contour"],"reveal_start":-1000,"reveal_frames":1}]}}],
"not_used":"no generated imagery, no text-to-speech, no synthesised sound, no dissolve (the source's own dissolve, clip frames 367-409, is cut out), no translucent blend"}
led['interpreter']={"file":"build/ops.py + build/segtest.py","sha256":[sha(os.path.join(CELL,'build/ops.py')),sha(os.path.join(CELL,'build/segtest.py'))],"note":"generic operations; holds no scene constants"}
json.dump(led,open(os.path.join(CELL,'ledger.json'),'w'),indent=1)
