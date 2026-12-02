/* Original UMP exporter. Execute only in a new empty licensed AE project.
   It does not overwrite existing files. Source and handoff remain inspectable. */
(function () {
 var d=UMP_DATA, errors=[], comp, offset=0; d.projectRoot=new File($.fileName).parent.fsName; var output=new File(d.projectRoot+'/ultra-motion.aep');
 if (!app.project) app.newProject();
 if (app.project.numItems>0) throw new Error('Open an empty project before running this generated script.');
 if (output.exists) throw new Error('OUTPUT_EXISTS: choose a new handoff folder/version.');
 function rgb(hex){return [parseInt(hex.substr(1,2),16)/255,parseInt(hex.substr(3,2),16)/255,parseInt(hex.substr(5,2),16)/255];}
 function txt(c,name,value,size,pos,color){var l=c.layers.addText(value);l.name=name;var prop=l.property('ADBE Text Properties').property('ADBE Text Document'),doc=prop.value;doc.fontSize=size;doc.font=d.theme.font;doc.fillColor=rgb(color);prop.setValue(doc);l.property('ADBE Transform Group').property('ADBE Position').setValue(pos);return l;}
 function fade(l,start,duration){var op=l.property('ADBE Transform Group').property('ADBE Opacity');op.setValueAtTime(start,0);op.setValueAtTime(start+duration,100);op.setTemporalEaseAtKey(1,[new KeyframeEase(0,60)],[new KeyframeEase(0,60)]);op.setTemporalEaseAtKey(2,[new KeyframeEase(0,60)],[new KeyframeEase(0,60)]);}
 function route(c,points,color){var l=c.layers.addShape();l.name='Editable route';l.property('ADBE Transform Group').property('ADBE Position').setValue([0,0]);var contents=l.property('ADBE Root Vectors Group'),group=contents.addProperty('ADBE Vector Group'),vectors=group.property('ADBE Vectors Group'),path=vectors.addProperty('ADBE Vector Shape - Group'),shape=new Shape();shape.vertices=points;shape.inTangents=[];shape.outTangents=[];for(var j=0;j<points.length;j++){shape.inTangents.push([0,0]);shape.outTangents.push([0,0]);}shape.closed=false;path.property('ADBE Vector Shape').setValue(shape);var stroke=vectors.addProperty('ADBE Vector Graphic - Stroke');stroke.property('ADBE Vector Stroke Color').setValue(rgb(color));stroke.property('ADBE Vector Stroke Width').setValue(d.width*.003);var trim=vectors.addProperty('ADBE Vector Filter - Trim');trim.property('ADBE Vector Trim End').setValueAtTime(.2,0);trim.property('ADBE Vector Trim End').setValueAtTime(2,100);return l;}
 var total=0;for(var i=0;i<d.scenes.length;i++)total+=d.scenes[i].durationFrames/d.fps;
 app.beginUndoGroup('Ultra Motion editable build');
 try {
  var master=app.project.items.addComp('UMP MASTER',d.width,d.height,1,total,d.fps);
  for(var i=0;i<d.scenes.length;i++){
   var s=d.scenes[i],duration=s.durationFrames/d.fps;
   comp=app.project.items.addComp(s.id,d.width,d.height,1,duration,d.fps);
   comp.layers.addSolid(rgb(d.theme.background),'Background',d.width,d.height,1,duration);
   if(s.media){var file=new File(d.projectRoot+'/'+s.media);if(!file.exists)throw new Error('Missing media: '+s.media);var footage=app.project.importFile(new ImportOptions(file));var fl=comp.layers.add(footage);fl.property('ADBE Transform Group').property('ADBE Scale').setValue([100*d.width/footage.width,100*d.width/footage.width]);fl.audioEnabled=false;}
   var title=txt(comp,'Title',s.title,d.width*.055,[d.width*.1,d.height*.36],d.theme.foreground);fade(title,0,.65);
   if(s.subtitle)txt(comp,'Subtitle',s.subtitle,d.width*.014,[d.width*.1,d.height*.7],d.theme.muted);
   if(s.kind==='map'&&s.geometry){route(comp,s.geometry.route,d.theme.accent);for(var j=0;j<s.geometry.pins.length;j++){var pin=s.geometry.pins[j];txt(comp,'Pin '+j,pin.label,d.width*.014,[pin.point[0],pin.point[1]-d.height*.035],d.theme.foreground);}}
   if(s.kind==='card'){
    for(var j=0;j<(s.fields||[]).length;j++){var row=txt(comp,'Field '+j,s.fields[j][0]+'    '+s.fields[j][1],d.width*.019,[d.width*.1,d.height*(.52+j*.065)],d.theme.foreground);fade(row,.3+j*.15,.4);}
    if(s.counter!==undefined){var counter=txt(comp,'Counter','0',d.width*.09,[d.width*.72,d.height*.65],d.theme.accent);counter.property('ADBE Text Properties').property('ADBE Text Document').expression='Math.round(easeOut(time,0,1.2,0,'+Number(s.counter)+')).toString()';}
   }
   var layer=master.layers.add(comp);layer.startTime=offset;layer.inPoint=offset;layer.outPoint=offset+duration;offset+=duration;
  }
  app.project.save(output);
  var status=new File(d.projectRoot+'/execution-status.json');status.open('w');status.write('{"status":"AEP_SAVED_RENDER_NOT_RUN","sceneCount":'+d.scenes.length+'}');status.close();
 } finally {app.endUndoGroup();}
})();
