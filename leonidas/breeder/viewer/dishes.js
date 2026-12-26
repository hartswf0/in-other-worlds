// written by bonsai.py: the builds from one Bonsai Tree box, for the game
export const DISHES = [
 {
  "id": "play-hut",
  "noun": "hut",
  "done": "The hut walks away. Its chimney still smokes.",
  "now": {
   "front foot": "One bird foot.",
   "back foot": "Two bird feet, one step apart.",
   "back lower leg": "Two legs. Nobody is on them.",
   "belly": "A bird with no head.",
   "floor": "A table that walks.",
   "walls": "A box that walks.",
   "left roof": "A bird house on legs.",
   "door": "The hut has a mouth.",
   "right eye": "The hut looks at you."
  },
  "could": [
   "Stop after the belly. Add a neck and a head. It is a big bird.",
   "Stop after the floor. It is a table that walks.",
   "Turn the black bar in each eye. The hut looks sad."
  ],
  "book": "box-hut"
 },
 {
  "id": "play-chiptree",
  "noun": "tree",
  "done": "Uncle Chip walks out of the pot.",
  "now": {
   "pot floor": "A small table.",
   "pot rim": "A black pot.",
   "back leg": "A stump that leans.",
   "head": "A tall tower.",
   "roots": "A stump takes a step.",
   "right arm": "A stump waves.",
   "nose and brows": "A monkey looks at you.",
   "low blossom, right": "Now it has a flower hat.",
   "top blossom": "A cherry tree in bloom."
  },
  "could": [
   "Stop after the nose. Add a round belly. It is a monkey.",
   "Take the arms off. Add two wings. It is an owl on a stump.",
   "Take the beard off. It is a young tree."
  ],
  "book": "box-chiptree"
 },
 {
  "id": "play-loco",
  "noun": "engine",
  "done": "A steam engine. It is afraid of a snake.",
  "now": {
   "rails": "A short railway.",
   "rims": "A cannon on two wheels.",
   "more ribs": "A cart that tips back.",
   "eye": "Somebody looks at you.",
   "crown": "An engine.",
   "frogs": "A cart full of frogs.",
   "snake head": "Now you see why."
  },
  "could": [
   "Look at the snake alone. It is a tap.",
   "Look at the wagon alone. It is a market cart.",
   "Turn the head of the snake. It looks at the frogs."
  ],
  "book": "box-loco"
 },
 {
  "id": "play-skunk",
  "noun": "skunk",
  "done": "The skunk smells a flower.",
  "now": {
   "back leg right": "Two legs. Nobody is on them.",
   "belly": "A box on legs.",
   "neck": "A black cat with no head.",
   "tail tip": "A tall black hook.",
   "skull": "It looks to one side.",
   "face": "A badger.",
   "white hair": "A skunk."
  },
  "could": [
   "Take the tail off. It is a badger.",
   "Take the flower off. Put it in a vase."
  ],
  "book": "box-skunk"
 },
 {
  "id": "play-dancer",
  "noun": "dancer",
  "done": "The flower dancer turns on one foot.",
  "now": {
   "lid": "A box.",
   "golden ring": "A cake.",
   "guests": "A cake with eight guests.",
   "thigh": "A lamp.",
   "chest": "A chess piece.",
   "skull": "A robot on one leg.",
   "back leg": "She kicks.",
   "more lace": "A snow tree.",
   "skirt of frogs": "A skirt made of frogs.",
   "flowers": "Her hair is a garden."
  },
  "could": [
   "Take the dancer off. It is a cake.",
   "Give her a leaf for a hat.",
   "Turn the stage. She turns with it."
  ],
  "book": "box-dancer"
 },
 {
  "id": "play-scorpion",
  "noun": "scorpion",
  "done": "The scorpion does not see the frog in its claw.",
  "now": {
   "leg left 4": "A table with eight legs.",
   "arm right": "A robot that wants a hug.",
   "claw right": "A crab.",
   "armour": "A crab with a coat.",
   "tail": "A teapot, or a crane.",
   "sting": "Do not touch."
  },
  "could": [
   "Take the tail off. It is a crab.",
   "Turn the head. It looks at the frog."
  ],
  "book": "box-scorpion"
 },
 {
  "id": "play-chiphead",
  "noun": "head",
  "done": "Uncle Chip tells a story. The frogs listen.",
  "now": {
   "coat": "A low hill.",
   "neck": "A hill with a post.",
   "face": "A blank sign on a post.",
   "sides of the head": "A box on a post.",
   "glasses": "An owl looks at you.",
   "nose": "A bird with a long beak.",
   "pipe": "A puppet with a pipe.",
   "back hair": "Long hair. No hat.",
   "brim": "A head under a table.",
   "crown": "An old face in a brown hat.",
   "sides of the hat": "A garden on a hat."
  },
  "could": [
   "Stop after the nose. It is a bird on a post.",
   "Take the hat off. Put flowers in the head.",
   "Take the pipe away. Put a flower there."
  ],
  "book": "box-chiphead"
 },
 {
  "id": "play-snail",
  "noun": "snail",
  "done": "The snail looks back. Three frogs ride on its tail.",
  "now": {
   "tail": "A raft with a tail.",
   "frogs": "A raft with three frogs.",
   "first ring": "A boat with a table.",
   "last ring": "A barrel on a boat.",
   "front line": "A wall with a ring.",
   "front spiral": "Half a shell.",
   "back spiral": "A shell with two faces.",
   "neck": "A shell with a bent pipe.",
   "face": "A snail smiles. It has no eyes."
  },
  "could": [
   "Stop after the riders. It is a ferry with three passengers.",
   "Stop after the neck. Add a beak. It is a swan.",
   "Turn the head. The snail looks at you."
  ],
  "book": "box-snail"
 },
 {
  "id": "play-gramophone",
  "noun": "gramophone",
  "done": "The gramophone plays flowers.",
  "now": {
   "back leg": "Two posts on a mat.",
   "gold band": "A box on two posts.",
   "back legs": "A box on four legs.",
   "record": "A table with a black record.",
   "crank": "A record player with a crank.",
   "neck": "A record player with a pipe.",
   "small rings": "A small lamp.",
   "round rim": "A gramophone.",
   "frogs": "The horn is full of flowers.",
   "rug frogs": "Petals fall on the rug."
  },
  "could": [
   "Take the crank off. Turn the horn down. It is a desk lamp.",
   "Leave the box out. The horn is a sunflower.",
   "Turn the horn. The gramophone plays to you."
  ],
  "book": "box-gramophone"
 },
 {
  "id": "play-peacock",
  "noun": "peacock",
  "done": "The peacock lifts one foot. The frog looks up.",
  "now": {
   "standing leg": "One leg.",
   "belly": "A tray on one leg.",
   "smooth back": "A boat on one leg.",
   "high feathers": "A chair with a high back.",
   "side feathers": "A big fan.",
   "lifted leg": "A fan takes a step.",
   "neck": "A bird with no head.",
   "head": "A peacock with no crest."
  },
  "could": [
   "Take the neck off. It is a tree in bloom.",
   "Close the fan. It is an ostrich.",
   "Turn the head. The peacock looks at the frog."
  ],
  "book": "box-peacock"
 },
 {
  "id": "play-rooster",
  "noun": "rooster",
  "done": "The rooster shouts. Two frogs run away.",
  "now": {
   "legs": "Two thin legs.",
   "claws": "Two feet with big claws.",
   "back": "A box on legs.",
   "breast feathers": "A box with a round shield.",
   "wings": "A bird with no head.",
   "neck": "A bird with a short neck.",
   "face": "A bird shouts.",
   "comb": "A hen with no tail.",
   "big tail feather": "A hen with a big handle.",
   "right gold lines": "A rooster with half a tail."
  },
  "could": [
   "Open the tail. It is a turkey.",
   "Take the tail and the comb off. It is a chick.",
   "Take the comb off. Make the tail flat. It is a roadrunner."
  ],
  "book": "box-rooster"
 },
 {
  "id": "play-octopus",
  "noun": "octopus",
  "done": "The octopus gives you a flower.",
  "now": {
   "rock top": "A black rock.",
   "right tip": "A snake on a rock.",
   "hanging arm": "A starfish on a rock.",
   "flower": "A flower in a vase.",
   "head box top": "A box with arms.",
   "eyes": "It looks at the flower.",
   "skin": "A shy octopus."
  },
  "could": [
   "Take the head off. It is a starfish.",
   "Stop after the flower. It is a vase.",
   "Turn the head down. The octopus sleeps."
  ],
  "book": "box-octopus"
 },
 {
  "id": "play-mermaid",
  "noun": "mermaid",
  "done": "The mermaid looks in the mirror.",
  "now": {
   "rock top": "A rock in the sea.",
   "tail front": "A ramp on a rock.",
   "fork of the tail": "A whale dives.",
   "shoulders": "A tail with shoulders.",
   "mirror": "She holds a mirror. She has no head.",
   "face": "She sees you.",
   "hair back, third lock": "Half of her hair.",
   "hair front, third lock": "Her hair is made of frogs.",
   "back scales 2": "A fish tail with scales.",
   "fin scales": "A pale fin."
  },
  "could": [
   "Stop after the fin. It is a whale that dives.",
   "Take the hair off. Put a hat on. It is a sailor with a fish tail.",
   "Turn the head. She looks at you."
  ],
  "book": "box-mermaid"
 },
 {
  "id": "play-cow",
  "noun": "cow",
  "done": "The cow brings you a flower.",
  "now": {
   "four legs": "Four posts in the grass.",
   "flowers": "A small garden.",
   "belly": "A table in a meadow.",
   "neck": "A table with a tongue.",
   "side hair": "A pink sheep with no head.",
   "tail": "A cow with no head.",
   "horns": "A bull with no face.",
   "eyes and nose": "A calf looks at you."
  },
  "could": [
   "Take the horns off. It is a sheep.",
   "Take the head off. It is a pink sofa.",
   "Turn the frogs. Now the cow has curls."
  ],
  "book": "box-cow"
 },
 {
  "id": "play-strongman",
  "noun": "strongman",
  "done": "The strongman lifts two flowers.",
  "now": {
   "leg right": "A bridge.",
   "back": "A table with boots.",
   "forearm right": "Hands up.",
   "jaw": "A robot.",
   "nose": "He has a frog for a nose.",
   "bar": "He dries the washing.",
   "right weight": "A strong robot.",
   "moustache": "An old man."
  },
  "could": [
   "Take the bar away. He surrenders.",
   "Put a long plate on his hands. He is a table.",
   "Stop after the legs. It is a bridge for frogs."
  ],
  "book": "box-strongman"
 },
 {
  "id": "play-teapot",
  "noun": "teapot",
  "done": "The teapot boils. The frogs lift the lid.",
  "now": {
   "bottom": "A plate.",
   "wall": "A round tower.",
   "handle": "A mug.",
   "bath": "Who is in there?",
   "lid": "A pagoda."
  },
  "could": [
   "Take the spout off. It is a mug.",
   "Put flowers in it. It is a vase."
  ],
  "book": "box-teapot"
 },
 {
  "id": "play-ostrich",
  "noun": "ostrich",
  "done": "The ostrich takes a big step. The frog looks up.",
  "now": {
   "feet": "Two shoes. Nobody is in them.",
   "thin front leg": "A post with a shoe.",
   "back thigh": "Two legs walk away.",
   "belly": "A long table that walks.",
   "back": "A beetle on two legs.",
   "neck": "A long neck. It has no head.",
   "eyes": "It sees you.",
   "right wing": "It has one wing.",
   "collar": "It is dressed for a party.",
   "frog and plants": "The frog has the best seat."
  },
  "could": [
   "Stop after the ribs. It is a table that walks.",
   "Take the wings off. It is a dinosaur.",
   "Put pink frogs on the body. It is a flamingo."
  ],
  "book": "box-ostrich"
 },
 {
  "id": "play-cat",
  "noun": "cat",
  "done": "The cat looks at the frog. The frog sits on its tail.",
  "now": {
   "legs": "A chair with paws.",
   "two joined layers": "A small table.",
   "neck": "A sofa with no cat.",
   "tail": "A pipe. A frog lives on it.",
   "head": "A box on a neck.",
   "eyes": "It sees you.",
   "muzzle": "It smells a flower.",
   "left ear": "It hears with one ear.",
   "right ear": "It hears everything."
  },
  "could": [
   "Stop after the grass. It is a sofa for a frog.",
   "Put the ears on the side. It is a dog.",
   "Take the ears off. It is an owl."
  ],
  "book": "box-cat"
 },
 {
  "id": "play-flamingo",
  "noun": "flamingo",
  "done": "The flamingo stands on one leg. Two frogs look up.",
  "now": {
   "bent leg": "The number four.",
   "belly": "A table on one leg.",
   "back": "A boat on a post.",
   "breast": "A bird with no neck.",
   "neck": "A question with no word.",
   "beak": "A bird with a black hook.",
   "face": "It sees you.",
   "breast feathers": "It has a pink shirt.",
   "last feathers": "Ninety-eight feathers. Each one is a frog.",
   "end of the shore": "It has cold feet."
  },
  "could": [
   "Stop after the belly. It is a table for a frog.",
   "Take the head off. Put a lamp there.",
   "Take the frogs off. It is a brown stork."
  ],
  "book": "box-flamingo"
 },
 {
  "id": "play-umbrella",
  "noun": "umbrella",
  "done": "Ninety-six frogs make a roof. Three frogs stay dry under it. One frog likes the rain.",
  "now": {
   "hook": "A big hook.",
   "stick": "A walking stick for a giant.",
   "cross on the stick": "A sign with no words.",
   "four corners": "A table on one leg.",
   "third row": "A table with a small hill.",
   "top and tip": "A dark umbrella. Where are the frogs?",
   "roof frogs, first side": "Twenty-four frogs climb on the roof.",
   "roof frogs, fourth side": "An umbrella made of frogs.",
   "puddle": "One frog likes the rain."
  },
  "could": [
   "Stop after the hook. It is a hook for a giant's coat.",
   "Stop after the corners. It is a table for a frog family.",
   "Take the hook off. It is a tree with pink flowers."
  ],
  "book": "box-umbrella"
 }
];
