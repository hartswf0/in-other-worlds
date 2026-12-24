// Keep the 4,096 interventions off the interaction thread.
importScripts('models.js','worlds.js','agent.js');
onmessage=e=>postMessage({id:e.data,result:Agent.catalog(e.data)});
