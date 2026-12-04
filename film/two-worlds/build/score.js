// writes the score the sound and the tests read: node score.js > score.json
const f = require('./film.js');
process.stdout.write(JSON.stringify({ dur: f.DUR, fps: f.FPS, S: f.S, order: f.ORDER, events: f.events(), rates: f.rates }, null, 1));
