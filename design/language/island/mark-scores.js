// Each line is one authored island score. Within a numbered plate the lines
// follow the original symbol order. Letters A–H and numbers 1–5 address beds.
const IslandScores = new Map();
function scorePlate(plate, text, singleId) {
  text.trim().split('\n').forEach((line,index)=>{
    const [title,program]=line.split('|');
    const id=singleId || plate+'-'+String(index+1).padStart(2,'0');
    if(!title||!program||IslandScores.has(id))throw Error('Invalid island score '+id);
    IslandScores.set(id,{title,program});
  });
}
scorePlate('', 'Cross the drovers’ road twice|path B2 D3 F4 F2 D3 B4; walk B2 D3 F4 F2 D3 B4','e009');
scorePlate('', 'Take Pip through three successive gates|fence C2 E2 G2; bridge C3 E3 G3; lead pip B3 C3 E3 G3 H3','e011');
scorePlate('', 'Finish the broken honeycomb wall|fence C2 E2 F3 E4 C4; reserve B3','e027');
scorePlate('', 'Leave a crescent landing beside the pond|water C2 D2 C3 D3 C4; bridge E2 E3 D4; walk E2 E3 D4','e030');
scorePlate('', 'Give the last frame a working doorway|stake C2 F2 C4 F4; latch open; lead ivo porch inside','e032');
scorePlate('v001',`
Turn a single planting sign into a tree|stake D2; orchard D3; walk D2 D3
Send Ivo and Pip on opposite rounds|lead ivo orchard fork porch; lead pip porch fork orchard
List the occupied beds and reserve the hourglass neck|survey B2 F2 B4 F4; reserve D3
Give the bracketed seedling room to grow|stake C2 C4 E2 E4; orchard D3
Mark both possibilities and walk the dry fork|stake B1 G1; choose D3 B2 G2
Make three chambers share one watercourse|channel B3 D3 F3; fence C2 E2; bridge C3 E3
Build the stamp that governs the next planting|mould B1; rule furrow; stride 3
Exchange the facing beds and leave the point of contact free|swap C3 E3; reserve D3
Seed a daughter orchard from the parent bed|orchard B2; copy B2 C2; copy C2 C3; copy C3 D3
Open separate timber and clay workstations|mould B2; bridge F2; lead ivo B2; lead nell F2
`);
scorePlate('v012',`
Draw the sheep together and send the dogs apart|lead dot D3; lead fern E3; lead pip B2; lead moss G4
Open the shutter and catalogue what was hidden|shutter open; survey B2 C2 D2 E2
Stop the approaching dog at the wavebreak|fence F2 F3 F4; lead pip B3 D3 E3
Split pursuer and quarry at the fork|lead pip fork gate; lead fern fork orchard
Break the final furrow out of its row|furrow B2 C2 D2 E2 F3; walk B2 C2 D2 E2 F3
Survey the accessible half and conceal the other|survey A2 B2 C2; shutter shut
Plant four windbreaks around the centre|orchard D1 B3 F3 D5; path D3
Join two grazing loops with a shared gate|path B2 C1 D2 C3 E3 F2 G3 F4; bridge D3
Grade three drainage steps down the slope|furrow B1 C2 D3; channel E4; water F5
Move the inner watering ring one bed east|water D2 C3 E3 D4; shift D2 E2; shift D4 E4
Bridge the crossing between two furrow bundles|furrow B2 C3 D4 B4 C3 D2; bridge C3
Hold runoff behind the lower retaining wall|fence B4 C4 D4 E4; water B3 C3 D3
Transfer seed at the crossing of two tracks|path B1 C2 D3 E4 B5 C4 E2; crop D3
Open a feeding gap between pen and planted strip|fence B2 C1 D2 C3; crop E2 F2 G2; bridge D2
Collect four feeder channels in one cistern|channel D2 C3 E3 D4; water D3
Move a closed pen to the right bank|fence E2 F1 G2 F3; path B2 C1 D2 C3
Unload the parcel at the end of the curved quay|bridge B3 C2 D2 E3; carry ivo; walk B3 C2 D2 E3; parcel E3
Throttle the canal at the narrow middle bed|water B1 C1 E5 F5; channel C2 D3 E4
Stagger three ring-fed orchard beds|orchard B2 D3 F4; water C2 E3 G4
Lead a drover along the climbing switchback|path B4 D4 D3 F3 F2; lead ivo B4 D4 D3 F3 F2
Give both sheep a common watering bed|water D3; lead dot C3; lead fern E3
Fence a diamond and plant its centre|fence D1 B3 F3 D5; crop D3
Weave the two grazing circuits through one crossing|path B2 C1 D2 E3 F4 G3 F2 E3 D4 C3; lead pip B2 D2 E3 F4 G3 F2 E3 D4 C3
Leave three breaks in the inspection circuit|stake C1 F2 D4; path D1 F3 C4; walk D1 F3 C4
Turn the flock east at each of three chevrons|lead dot B2 C3 D2 E3 F2 G3; lead pip B3 D3 F3
Distribute one stream into three nursery beds|channel B3 C3 D3; water E2 E3 E4; crop F2 F3 F4
Terrace a rising pair of seed rows|furrow B4 C4 D3 E3 F2 G2; crop C4 E3 G2
Join two paddocks at a single trough|fence B2 B4 F2 F4; water D3; lead dot C3; lead fern E3
Repair the breach in the circular fence|fence C2 D1 E2 E4 D5 C4 B3; fence F3
Drain both sides toward the centre ditch|channel B2 C3 F2 E3 D3; water D4
Plant four lobes around a pollinator bed|orchard C2 E2 C4 E4; crop D3
Cut two ascending footpaths into the grass|path B4 C4 C3 D3 D2 E2; walk B4 C4 C3 D3 D2 E2
Separate crossing streams with a timber aqueduct|channel C2 D3 E4 C4 E2; bridge D3
Gate a broken loop with a straight inner lane|fence B3 C2 E2 F3 E4 C4; path C3 D3 E3
Sow a falling trail of grain for Fern|crop B1 C2 D3 E4 F5; lead fern B1 C2 D3 E4 F5
Exchange the destinations of two crossing watercourses|channel B2 C2 D3 E4 F4 B4 C4 E2 F2; swap F2 F4; water F2
Link six workstations in a delivery route|stake B2 D1 F2 F4 D5 B4; lead ivo B2 D1 F2 F4 D5 B4
Keep the middle of the cell cluster vacant|crop C2 D2 E3 E4 D4 C3; reserve D3
Orbit the survey post and return to the sightline|stake E3; walk C3 D2 F2 G3 F4 D4 C3 E3
Interleave a wet and a dry test strip|water B2 D2 F2; furrow C2 E2 G2; survey B2 C2 D2 E2 F2 G2
`);
scorePlate('v026',`
Open the cottage to the horizon path|latch open; path H3 G3 F3; lead nell inside porch hill
Inventory an empty frame before sowing|survey C2 E2 C4 E4 D3; reserve D3
Watch Pip reach the east survey peg|stake G3; lead pip G3; lead nell F3
Build a three-step loading stair|cast C4; bridge D3; stake E2; parcel E2
Give the players four ends of a cross to visit|lead pip B3 F3; lead moss D1 D5
Survey the enclosure and deliver one portion to stores|survey C2 E2 E4 C4; lead ivo C4 gate; deposit 1
Repeat a clockwise planting stroke|furrow C2 E2 E4 C4; walk C2 E2 E4 C4 C2
`);
scorePlate('v024',`
Put the keeper inside a wire sheepfold|fence C2 E2 C4 E4; lead nell D3
Inspect the same mound along two sightlines|survey B2 D3 F4; walk B4 D3 F2
Plant a canopy above a branching drain|orchard D2; channel D3 C4 E4 B5 F5
Allocate the three overlapping grazing claims|crop C3 D2 E3; lead dot C3; lead fern E3; reserve D3
Divide the field into watered and dry halves|water B2 C2 B3 C3; furrow F2 G2 F3 G3
`);
scorePlate('v033',`
Sow four successively shorter rows|crop B1 C1 D1 E1 B2 C2 D2 B3 C3 B4
Frame the hill with two orchard markers|orchard F1 H1; lead nell F1 hill H1
Have Pip reenact the last recorded walk|replay pip
Leave a vacant frame around the workbench|stake B1 E1 E3 B3; reserve C2
Relay the call to Moss at the bell|address moss; lead ivo bell; lead moss bell porch
File the present field beneath the last survey|save archive33; survey B2 D3 F4
Retrieve the nearest edible plot from the register|foodindex; visitfood nell
Describe the three occupied workstations|survey B1 D3 F5; walk B1 D3 F5
Stake a possible orchard without planting it|stake C2 E2 C4 E4; reserve C3
Join three timber platforms into a loading bay|bridge D3 E3 E4; parcel E4
Set the built platform against its survey marks|stake C2 G2 C4 G4; bridge E3; walk E3
Inspect the differences between the two test beds|compare C3 F3; walk C3 F3
Split the delivery between a dry and a wet destination|carry ivo; choose E3 dock orchard; unload
Regrow a harvested bed from seed stock|spend 1; crop C3 E3; walk C3 E3
Turn a straight seed line into an undulating hedge|orchard B3 C2 D3 E4 F3; soil C3 E3
Walk a complete eight and deliver at its centre|carry ivo; walk B2 C1 E3 F5 G4 F3 E3 C5 B4 B2 E3; parcel E3
Expose one quarter of the allotment to grazing|fence E1 E2 E3 F3 G3 H3; bridge F3; crop G2
Open two nested gates on the road to the porch|fence C2 C4 E2 E4; bridge C3 E3; lead pip C3 E3 porch
Make the dry branch the permanent delivery road|choose C3 D2 D4; pavechoice; path E3 F3 G3
Frame an observation grid around a vacant centre|stake C2 D2 E2 C3 E3 C4 D4 E4; reserve D3
Map the orchard and harbour on one survey walk|lead nell orchard C3 D3 dock; survey C3 D3
Give the two players opposing starting positions|lead pip B3; lead moss G3; stake B3 G3
Run a gate test inside a fenced plot|fence D2 F2 D4 F4; bridge E3; lead dot E3
Store a baseline before predicting the flock route|save trial33; predict
Swap two planting instructions across the fence|swap C2 F2; swap C3 F3; walk C2 F2
Plant only the common part of two field strips|furrow B3 C3 D3 E3 D2 D4; crop D3
Exchange the terminal beds of two paths|path B2 C3 D4 F2 E3; swap D4 F2; walk B2 C3 F2
Seed a smaller nursery inside the first nursery|orchard B2 F2 B5 F5; crop C3 E3 C4 E4
Lay the new bed over a recoverable surface|save layer33; furrow B3 C3 D3 E3 F3
Establish relay posts between the village and harbour|stake B2 D3 F4; lead ivo porch B2 D3 F4 dock
Send Pip from the bell to three field stations|address pip; lead pip bell F3 G3 H3
Compare four adjacent seed trials|crop B2; orchard C2; furrow D2; channel E2; survey B2 C2 D2 E2
Translate a film strip into a walking circuit|path B1 D1 F2 F4 D5 B4; lead nell B1 D1 F2 F4 D5 B4
Use one nursery to populate a second|crop B2; copy B2 F3; copy F3 G3; copy G3 G4
Keep two incompatible layouts on opposite banks|water D1 D2 D3 D4 D5; orchard B2 C3; crop F2 G3
Restore the archived field and test its forage|restore archive33; predict
`);
scorePlate('v034',`
Bring both sheep into a single feeding cluster|crop E2 F2 E3; lead dot E2; lead fern F2
Connect north and south beds with a meridian|channel D1 D2 D3 D4 D5; bridge D3; walk D1 D3 D5
Draw irrigation inward through a spiral ditch|channel B1 F1 F4 C4 C2 E2 E3; water E3
Retain two contour traces from one survey|survey B3 D2 F3; furrow B3 C2 D2 E3 F3; path B4 C3 D3 E4 F4
Take the keeper to the viewing window before surveying|shutter open; lead nell window; survey C2 D3 E4
Send seed outward from one central store|crop D1 B3 F3 D5; cast D3
Inspect alternate facets of the seed bed|survey A1 C1 E1 G1 B2 D2 F2 H2
Pass a parcel through the harbour and cottage gates|latch open; carry ivo; lead ivo dock porch inside D2; parcel D2
Cut a diagonal access lane across planted strips|crop B2 C2 D2 E2 B3 C3 D3 E3; path B1 C2 D3 E4
Plant each bank beside a divided watercourse|channel D3 C2 E2; crop B2 F2; bridge D3
Expose three different layers across the hillside|soil B2 C2 D2; furrow B3 C3 D3; channel B4 C4 D4
Water two peaks separated by one dry bed|water C2 E2; furrow D3; crop C3 E3
Narrow two planting grids toward their meeting point|crop A2 B2 B3 G2 H2 G3; path C3 F3 D4 E4
Mark the point where a circular patrol leaves its orbit|walk C2 E2 F3 E4 C4 B3 C2 G1; stake G1
Divert runoff around the common pasture|channel C2 E2 F3 E4 C4 B3; crop D3
Survey three contour levels for missing seed|survey B4 D3 F2; stake F2
Release Fern to the first reachable crop|graze fern
Stop the dogs on either side of the gate|lead pip D3; lead moss F3; fence E3
Record the current pasture before the next pass|save recording34; stake A1
Return the recording to the pasture|restore recording34; walk A1
Mix two crop stocks into one forage strip|collect C3 F3; crop D3 E3
Separate the stored section into three materials|channel F1 F2; furrow F3 F4; cast F5
Archive the western test row for comparison|save west34; survey A3 B3 C3 D3
Compile a new two-bed planting interval|mould C1; rule orchard; stride 2
Send one player through a three-goal course|stake B2 D4 G2; lead moss B2 D4 G2
Build an open corner for a new pasture|fence B2 C2 D2 B3 B4; crop C3; bridge D4
Join the broken ends of two old patrol loops|path C1 B2 C3 D2 E3 F2 E1; bridge D2; walk C3 D2 E3
Explore from the survey centre to the harbour|stake D3; lead nell D3 hill dock
`);
scorePlate('v036','Complete the seventh cell with a nursery|stake C2 E2 F3 E4 C4 B3; crop D3');
scorePlate('v038',`
Register four instructions as a bed-by-bed inspection|survey B2 B3 B4 B5; walk B2 B3 B4 B5
Run the last walk with the other dog|replay moss
Steer Pip through the two controller gates|bridge C2 G4; lead pip porch C2 G4 gate
Switch the cottage to a manually latched enclosure|auto off; latch shut; lead ivo porch
Reserve one unexposed film frame in the row|stake B2 F2 B4 F4; reserve E3
Send two keepers around matching halves of a figure eight|lead ivo B2 D3 B4 B2; lead nell F2 D3 F4 F2
Stack a reversible nursery over the survey layer|save layers38; orchard D2 E2; crop D3 E3
Take a field inventory from the camera station|stake G2; lead nell G2; survey F2 F3 G3 H3
`);
scorePlate('v043','Send the flock around a fixed watering nucleus|water E3; lead dot D2 F2 G3 F4 D4; lead fern D4 F4 G3 F2 D2');
scorePlate('v041',`
Survey six beds around the hillside crown|survey C2 D1 F2 F4 D5 B4; stake D3
Keep a record inside an unplanted hexagonal opening|stake C2 E2 F3 E4 C4 B3; reserve D3
Open the side shutter in three inspection stops|shutter open; lead ivo window E2 D3 C4; survey E2 D3 C4
Compare the yields of two speckled lobes|compare B3 F3; collect B3 F3
Increase planting density toward the lower terrace|crop D1 C2 E2 B3 D3 F3 B4 C4 D4 E4 F4
Face a line of crescent beds toward the sunrise|furrow B2 D2 F2; crop C2 E2 G2; walk B2 D2 F2
Place the census post inside the dotted eye|stake E3; survey C2 E2 G3 E4 C4
Plant shoots on the crest above the drainage basin|orchard D1 E1; crop C2 F2; water D4 E4
Reassemble a tiled nursery from separated cuttings|orchard B2 G2; copy B2 D3; copy G2 E3
Give the path between two arches a public address|bridge C3 F3; address pip; lead pip C3 F3
Protect a wing-shaped pollinator margin|crop B2 C3 D3 E3 F2; fence D2
Set a baseline stake beneath the specimen bed|stake C4 D4 E4; survey C3 D3 E3
Transplant a cutting along the slanted terrace|orchard B4; shift B4 C3; copy C3 D2
Open a narrow passage beside the labelled plot|fence F1 F2 F3 F4; bridge F2; stake G2
Scatter forage outward from the compost mound|crop D2 B1 F1 B3 F3; core D3
Store specimens in three labelled bins|cast C4 D4 E4; survey C4 D4 E4
Graft three leaf fragments into one nursery|orchard C2 D3 E4; walk C2 D3 E4
Place crop markers above both pollinator wings|crop B3 F3; stake B2 F2; survey B3 F3
Plant a shelter strip alongside the exposed slope|orchard B1 C2 D3; furrow B2 C3 D4
Open a sightline into the centre of the specimen bed|path H3 G3 F3; stake E3; survey D3 E3 F3
Build a stair beneath the planting sign|stake F1; cast E2; bridge D3; path C4
Round the ends of a straight nursery row|orchard B3 G3; crop C3 D3 E3 F3
Insert a new command between two planting rows|furrow B2 C2 D2 B4 C4 D4; mould C3; rule crop
Bend the irrigation header around an existing bed|channel B2 C2 D3 E3 F2; bridge D3
Cast a raised platform for the heavy title block|cast D2 E2 D3 E3; parcel E3
Support the seed shelf on three thin stakes|stake C3 E3 G3; bridge D3 F3; parcel F3
Let the top row drain down into the wave basin|channel B1 C1 D1 D2 D3 E4; water E4
Frame one named bed inside a larger enclosure|fence B1 F1 B5 F5; stake C2 E2 C4 E4; crop D3
Offset alternating letters of the planting row|crop B2 C3 D2 E3 F2 G3; swap C3 E3
Split the field label above and below its baseline|path B3 C3 D3 E3 F3 G3; orchard C2 E2; crop D4 F4
Break a solid seed row into two growing rings|soil C3 D3 E3; crop B2 C1 D2 C3 E2 F1 G2 F3
Archive the old surface before planting the header|save pages41; stake D1; crop B2 C2 D2
Link the survey dots into a delivery itinerary|stake B4 D2 G4; lead ivo dock B4 D2 G4
Set three observation posts on the approach to the hill|stake B4 D3 F2; lead nell B4 D3 F2 hill
Raise the loading stair above the marking bed|mould C4; cast C3 D2; bridge E1; parcel E1
Route a seed tray to one of two empty outputs|cast C2 D2 E2; carry ivo; choose F2 F1 F3; unload
Unfold the work panels to cover two rows|bridge C2 D2 E2 C3 D3 E3
Send the keeper through an outer and an inner doorway|bridge C3 E3; latch open; lead nell C3 E3 porch inside
Split the work gang between orchard and harbour|lead ivo orchard; lead nell dock; stake D3
Survey the front frame and preserve the rear surface|save frames41; survey B2 G2 B4 G4
Mark the first and last beds of a film strip|stake B2 G2; furrow C2 D2 E2 F2
Send Pip across four successive frame positions|lead pip B2 D2 F2 H2; survey B2 D2 F2 H2
Inspect three beds with different uses|crop C2; orchard D3; furrow E4; inspect C2 D3 E4
View the pen through a single marked aperture|stake G3; lead nell window G3; survey G2 G3 G4
Set the final countdown bed before releasing Pip|stake G2; address pip; lead pip G2 gate
Compare the two beds beside the title marker|stake D3; compare C3 E3; walk C3 D3 E3
Lay specimens into two inspectable rows|cast B2 D2 F2 B4 D4 F4; survey B2 D2 F2 B4 D4 F4
Follow three waymarkers from the quay to the hill|stake E5 F3 G1; lead ivo dock E5 F3 G1 hill
Make the keeper walk the checkerboard diagonal|path B1 C2 D3 E4 F5; lead nell B1 C2 D3 E4 F5
Leave a legible framing edge around the projected bed|stake B2 F2 B4 F4; furrow C3 D3 E3
Admit one keeper through the village door|latch open; lead nell porch inside
Build the wire corners of a temporary equipment room|stake C2 F2 C4 F4; parcel C2
Narrow the approach through three nested openings|fence B1 H1 C2 G2 D3 F3; lead pip E1 E2 E3
Join the ring path to a stepped landing|path C2 D1 E2 D3; cast E3; bridge F4
Lead both sheep down the fenced perspective lane|fence C2 C3 F2 F3; lead dot D2 D4; lead fern E2 E4
Reserve the centre of progressively smaller squares|stake A1 H1 A5 H5 C2 F2 C4 F4; reserve E3
Bring two observers face to face across the bed|lead nell C3; lead ivo E3; inspect D3
Build adjoining stalls behind the arched fence|fence B2 D2 F2 B4 D4 F4; crop C3 E3; bridge D3
Cut out the blocked square in a torn enclosure|fence C2 D2 E2 C3 E3 C4 D4 E4; soil E3; reserve D3
Walk the length of a receding colonnade|stake B2 C2 D2 E2 F2 G2; lead ivo B3 C3 D3 E3 F3 G3
`);
scorePlate('v042',`
Bow the approach road around the cottage plot|path B2 C2 D3 E3 F2 G2; lead nell B2 D3 G2
Divide a hillside nursery into three rooms|fence B2 D2 F2 B3 D3 F3; orchard C3 E3; crop G3
Record four successive beds as film frames|survey B2 C2 D2 E2; save frames42
Give each room a separate entrance|fence B2 D2 F2 G2; bridge C2 E2; path C3 E3 G3
Rig a landing beside the stream|channel B4 C3 D2; stake E2 E4; bridge D3; lead ivo dock D3
Admit the two observers through one doorway|latch open; lead nell porch inside; lead ivo porch inside
Dispatch the dogs along separate circuit branches|lead pip fork hill; lead moss fork dock; address moss
Climb to the beacon before entering the house|lead nell hill porch; latch open; lead nell inside
Press three impressions into the enclosed yard|fence C2 F2 C4 F4; mould D3; cast D2 E2 E3
Plant an ascending street of orchard trees|path B4 C4 D3 E3 F2; orchard B3 C3 D2 E2 F1
`);
scorePlate('v050',`
Keep a grazing clearing at the woodland edge|orchard C2 C3 C4; crop D3; lead dot E3
Stake the long axis of a faint pond|water E2 E3 E4; stake E1 E5; survey E2 E4
Cut a narrow drinking inlet beside the round bed|crop E3; channel C2 D3; water D4
Open a lookout in the hedge for Nell|fence C2 D2 E3; soil D2; lead nell D2; shutter open
Pinch the paddock into one crossing|fence C2 E2 C4 E4; bridge D3; lead fern D3
Stand Pip at the neck while Dot takes the fork|lead pip D3; lead dot C2 D3 E4
Repair a worn ring with two new posts|path D2 E3 D4 C3; stake C2 E4; walk D2 E3 D4 C3
Cut a round landing into the flooded bank|water B2 C2 B3 C3 B4; bridge C3 D3; parcel D3
Take a soil core inside a sample frame|stake C2 F2 C4 F4; core D3; inspect D3
Graft a forked orchard around a grass bed|crop D3; orchard D4 C3 B2 E3 F2
Harvest the crescent along the western edge|crop C2 B3 C4; collect C2 B3 C4
Keep an open court inside a dark windbreak|fence C2 D2 E2 C3 E3 C4 D4 E4; path D3
Inspect the pupil through the open shutter|shutter open; lead nell window; inspect D3
Reserve a grazing refuge inside the tree belt|orchard C2 D2 E2 C3 E3 C4 D4 E4; crop D3
Lay a fallen branch across the drinking pool|water C2 D2 E2 D3 D4; bridge C3 D3 E3; lead moss C3 E3
Separate wet and dry rings with stepping stones|channel C2 E2 C4 E4; path D2 D4; bridge C3 E3
Set a branching nursery inside a measuring ring|stake B2 F2 B4 F4; orchard D4 D3 C2 E2; survey C2 E2
Plant a shelterbelt on the exposed rim|orchard C1 D1 E2 F3 F4; crop E3 E4
Sample four radii from the same centre|core D2 E3 D4 C3; survey D2 E3 D4 C3
Scatter forage around a fixed survey pin|stake D3; crop B2 E1 G3 F5 C4
Count the edge beds still carrying forage|fence B2 B3 B4; survey C2 C3 C4
Cut a lookout into the dark hedge|fence C2 C3 C4 D4; path C3 D3; lead nell C3
Bisect a seeded patch with a drainage cut|crop C2 D2 E2 C3 D3 E3; channel D2 D3 D4
Give two banks separate landing steps|water C3 D3 E3 F3; bridge C3 F3; lead ivo C3 F3
Scratch irrigation furrows outward from a well|water D3; furrow D2 F3 D4 B3
Take a circular baseline of the pasture|survey D2 E3 D4 C3; save pale26
Bring Nell into the specimen frame to inspect the bed|stake C2 E2 C4 E4; lead nell D3; inspect D3
Bring the flock between two shelterbelts|orchard C2 B3 C4 E2 F3 E4; lead dot D2 D3; lead fern D4
Enclose a white yard with two curved paths|path C2 B3 C4 E2 F3 E4; soil D3; parcel D3
Stake the surviving stem and collect the scattered crop|stake C3; collect B2 F4 G2; survey B2 F4 G2
`);
scorePlate('v051',`
Plant isolated pockets of forage for the flock|crop B1 G2 C4 H5; foodindex
Give three observation plots different surfaces|core B3; water D3; orchard F3; compare B3 D3 F3
Register a soil sample beside its field marker|stake C3; core D3; inspect D3
Route runoff around an elevated orchard centre|orchard D3; channel C2 D2 E3 D4 C4 B3
Trace the boundary between hot dry soil and water|water C2 D3 E4; soil B2 C3 D4; walk B2 C3 D4
Break the solid hedge into scattered field posts|fence B2 C2 D2; stake E2 F3 H4
Bridge the break in a jagged tidal channel|channel B2 C3 D2 E3 F2; bridge D2; lead fern D2
Repair a fractured orchard with two grafts|orchard B3 F3; copy B3 C3; copy F3 E3; stake D3
`);
scorePlate('v052',`
Sample three worlds on one transect|core B3 D3 F3; compare B3 D3 F3
Carry water from the globe bed into the title strip|water C3; channel D3 E3 F3; crop F2
Expose three layers in a cutaway plot|soil C3; core D3; furrow E3; survey C3 D3 E3
Cross two irrigation signals at a planted centre|channel C2 E2 C4 E4; crop D3; inspect D3
Open a succession of crescent landings|water B2 D2 F2; bridge C2 E2 G2; walk C2 E2 G2
Trace windfall fragments with survey stakes|stake B4 C2 E3 G1; survey B4 C2 E3 G1
Send Moss past three orbital stations and home|lead moss porch B2 E2 F4 porch
Exchange the contents of paired sample basins|water C3; core F3; swap C3 F3
`);
scorePlate('v053',`
Carry the path across an interrupted wave|path B3 C3 F3 G3; channel D2 E3; bridge D3 E3
Print the same cast on opposite sides of a boundary|channel D1 D2 D3 D4 D5; cast C3 E3
Secure a dry strip between two tidal pools|water B2 C3 B4 F2 E3 F4; path D2 D3 D4
Divide a stream around an orchard island|channel B3 C2 D2 E3 C4 D4; orchard D3
Station Nell between the portrait window and the surf|shutter open; lead nell window dock
Compare three lenses on the same strip|water C3; core D3; mould E3; compare C3 D3 E3
Plough three parallel current lines|furrow B1 C1 D1 B3 C3 D3 B5 C5 D5
Lead the sheep inward around a whirlpool|water D3; lead dot B2 E2 E4 C4 C3
Plant the hill above two contour terraces|furrow B4 C4 D4 D3 E3; orchard E2; lead nell hill
Dismantle a planting block into nursery cuttings|crop C2 D2 C3 D3; shift D2 F2; shift C3 B4; shift D3 F4
Compare the forage where two seeded patches meet|crop C2 C3 D3 E3 E4; compare C3 D3 E3
Recall both dogs from the tips of the star|lead pip hill bell; lead moss dock bell; address pip
Survey three fence runs of increasing length|fence B4 D3 D4 F2 F3 F4; survey B4 D3 F2
Weave crossings into a gridded water bed|channel C2 D2 E2 C3 D3 E3 C4 D4 E4; bridge D2 C3 E3 D4
Cut a side entrance into the rounded court|fence C2 D2 E2 C3 E3 C4 D4 E4; bridge E3; lead pip E3 D3
Make a torn opening along the specimen frame|stake B2 D2 F2 B4 D4 F4; reserve F3; path E3 E4
Hang the collar register at the arch|fence C2 E2; bridge D2; address moss; lead moss D2
`);
scorePlate('v055',`
Drive Fern through the gap in a brush ring|fence C2 D2 E2 C3 C4 D4 E4; lead fern F3 E3 D3
Call Pip past three markers beside the stream|channel B4 D4 F4; stake B2 D2 F2; lead pip B2 D2 F2
Index the forage spots across the globe bed|crop B2 C4 E1 F3 G4; foodindex
Join triangular paddocks at a shared gate|fence B2 B4 C3 F2 F4 E3; bridge D3; lead dot D3
Carry a parcel through receding gate frames|stake B1 B5 D2 D4 F2 F4; carry ivo; walk B3 D3 F3; parcel F3
Sign a witness route with two field stakes|walk B2 C4 D2 E4 F2; stake B2 F2
Distribute eight plantings around one well|water D3; crop C2 D2 E2 C3 E3 C4 D4 E4
Cross two alternating rows of crops and paths|crop B2 D4 F2 B4; path C3 E3; walk B4 C3 D2 E3 F4
Station Ivo beside the column at the arch|stake F3; bridge E3; lead ivo F3; lead moss E3
Cut a W-shaped route through the mesh|fence B2 C2 D2 E2 F2; path B2 C4 D3 E4 F2; walk B2 C4 D3 E4 F2
Feed four long channels from the central pond|water D3; channel B3 C3 E3 F3 D1 D2 D4 D5
Count seedlings surrounding a reserved clearing|reserve D3; survey C2 D2 E2 C3 E3 C4 D4 E4
Cast two blocks to identify the stock yard|mould D3; cast C3 E3; parcel D3
Exchange two sheep along overlapping circuits|lead dot B3 C2 E2 F3; lead fern F3 E4 C4 B3
Thin a dense planting toward the east|crop B2 B3 B4 C2 C3 C4 D2 D4 E3 F2; survey B3 D3 F3
Guide Moss through the arch to the beacon|bridge D3; stake C3 E3; lead moss D3 hill
Survey the intersections of a gridded globe|furrow C2 D2 E2 C3 E3 C4 D4 E4; survey C2 E2 C4 E4
Gather fragments from both arms of a crossing|collect B2 F4 B4 F2; parcel D3; lead ivo D3
`);
scorePlate('v056',`
Lead both dogs around intersecting patrols|lead pip C2 E2 F3 D4 C2; lead moss B3 D2 F3 D4 B3
Cut an offset gate between adjacent plots|fence C2 D2 E2 D3 E4 F4; bridge D3; walk C3 D3 E3
Inspect the hillside from the cottage shutter|shutter open; lead nell window hill; survey E2
Run a continuous double circuit with Pip|lead pip D3 B2 B4 D3 F2 F4 D3
Stake a sample at the centre of nested terraces|furrow B2 C1 E1 F2 F4 E5 C5 B4; core D3; inspect D3
Open the door and escort Fern to the sill|latch open; lead ivo porch; lead fern yard porch sill
Meet the parcel at the intersection of two patrols|parcel D3; lead pip B2 D3 F4; lead moss F2 D3
Join a fallow lobe to a cultivated lobe|soil C2 C3 C4; crop E2 E3 E4; bridge D3
Mark a four-way meeting and send Nell to the outlier|path C3 E3 D2 D4; stake G2; lead nell D3 G2
Bring Dot over the horizon to the upper pasture|crop F2; lead dot B4 C3 E3 F2
`);
scorePlate('v057',`
Cut a sheep gate through overlapping boundaries|fence B2 C3 B4 E2 D3 E4; bridge D3; lead dot D3 E3
Bring both shepherds to a shared observation plot|lead nell B3 D3; lead ivo F3 D3; inspect D3
Plant an inner nursery within an outer orchard|orchard B2 D1 F2 F4 D5 B4; crop C3 D3 E3
Open opposite sides of the pasture|fence D2 D4; path B3 C3 E3 F3; lead fern B3 D3 F3
Reduce the nursery series to one mother plant|crop B2 B3 B4 D2 D3 F3; orchard G3; save mother57
Connect two isolated food beds over a flooded neck|crop C3 E3; water D2 D3 D4; bridge D3; graze dot
Write a second crop over an archived first planting|crop C2 D3 E4; save under57; orchard C4 D3 E2
Place a parcel in the clearing beyond the orchard|orchard C2 D2 E3 D4 C4; parcel F3; lead nell F3
Return Fern to the crossing after visiting both paddocks|lead fern D3 C2 B3 C4 D3 E2 F3 E4 D3
Gather three residents at three orbital stations|lead ivo B2; lead nell F2; lead pip D4
`);
scorePlate('v058',`
Leave a shared drinking place between two herds|water D3; lead dot C3; lead fern E3; inspect D3
Wedge open the cottage for the returning dog|auto off; latch open; lead moss hill porch inside
`);
scorePlate('v059',`
Release the hand latch for Nell at the black doorway|auto off; latch open; lead nell porch inside
Introduce Moss and Fern at the edge of the pen|lead moss meadow gate; lead fern pen gate
Send Ivo around the fork and back by the jetty|lead ivo fork orchard fork dock fork
Let the inhabitant step outside and close the shutter|latch open; lead nell inside porch yard; shutter shut
Store an inner garden inside the outer garden record|save outer59; orchard B2 F2 B4 F4; crop D3; save inner59
Send three residents to the three ends of a fork|lead nell fork hill; lead ivo fork dock; lead moss fork orchard
Move the opening across an otherwise solid barrier|fence B3 C3 D3 E3 F3; bridge E3; lead pip E3
Swap the soil and water on two touching banks|soil C3; water E3; swap C3 E3; survey C3 E3
Follow a seed through three material states|furrow C3; crop D3; orchard E3; walk C3 D3 E3
Bring people and animals to a common pasture|crop C3 D3 E3; lead nell C3; lead pip D3; lead fern E3
`);
scorePlate('v060','Traverse three hillside panels from landing to summit|lead nell dock orchard hill; survey B4 D3 F2; save hillside60');
