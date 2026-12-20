// CrowPanel DIS08070H V3.0 • dimensions in mm; positive Z toward viewer.
// Select a print-ready part below or use openscad -D 'part="back"' ...
part="assembly"; // [assembly,back,diffuser,bezel,stand,test_back,test_diffuser,test_bezel]
$fn=48;
eps=0.02;
width=205; height=128;
pcb_hole_pitch=[174,97];
pcb_seat=10;
visible_center=[-1.49,2.24];
window=[157,89];
tilt=20;  // backward from vertical
cradle_gap=23.8;
function mount_xy()=[for (i=[-1,1],j=[-1,1]) [i*pcb_hole_pitch[0]/2,j*pcb_hole_pitch[1]/2]];
function lid_xy()=[for (i=[-1,1],j=[-1,1]) [i*83,j*55.55]];
module slab(w,h,r,z,t){
 translate([0,0,z]) linear_extrude(t) offset(r=r) square([w-2*r,h-2*r],center=true);
}
module ring(w,h,r,iw,ih,ir,z,t){
 difference(){slab(w,h,r,z,t);slab(iw,ih,ir,z-eps,t+2*eps);}
}
module pin(p,r,z,t){translate([p[0],p[1],z]) cylinder(r=r,h=t);}
module keyhole(x){
 // Hanging the case lowers it 8 mm from the entry position.
 hull(){pin([x,13],2.25,-1,5);pin([x,21],2.25,-1,5);}
 pin([x,13],4.6,-1,5);
}
// Right side, above center. Strap heads sit beside the jacket inside the case.
cable_y=26;
tie_centers=[73,84];
module cable_cuts(){
 // Pass through both walls below the LED band. Radiused section, flat roof.
 translate([91,cable_y,6.25]) rotate([90,0,90])
  linear_extrude(13) offset(r=1) square([5,4],center=true);
 for(x=tie_centers){
  // Recess the rear strap run, leaving a 2.2 mm bridge under the cable.
  translate([x-1.8,cable_y-7.5,-eps]) cube([3.6,15,1.3+eps]);
  for(side=[-1,1])
   translate([x-1.8,cable_y+side*5.5-2,-eps]) cube([3.6,4,4]);
 }
}
module back(){
 difference(){
  union(){
   slab(width,height,8,0,3);
   translate([78.5,cable_y,0]) slab(21,19,2,2.9,0.6);
   ring(width,height,8,200,123,6,2.9,10.1);
   ring(201.7,124.7,6.35,198,121,5,12.9,1.3);
   ring(190,114,4,185,110,2,2.9,18.1);
   for(p=mount_xy()) pin(p,3.3,2.9,pcb_seat-2.9);
   for(p=lid_xy()) pin(p,3.25,2.9,18.1);
  }
  for(p=mount_xy()) pin(p,1.05,pcb_seat-6,7);
  for(p=lid_xy()) pin(p,1.25,12.5,10);
  cable_cuts();
  for(x=[-55,55]) keyhole(x);
  // USB-C plug body enters the tunnel; centered on the STEP connector.
  translate([-105,-10,4.0]) cube([16,18.6,9.3]);
  // Feed the LED wires through the inner fence into the electronics cavity.
  translate([29,-58,15]) cube([6,5,4]);
 }
}
module diffuser(){
 union(){
  ring(width,height,8,202.2,125.2,6.6,13,6.6);
  difference(){
   ring(width,height,8,192,116,5,19.5,1.5);
   // Leave 0.4 mm radial clearance around the four lid screw bosses.
   for(p=lid_xy()) pin(p,3.65,19.5-eps,1.5+2*eps);
  }
 }
}
module opening(z,t){
 translate([visible_center[0],visible_center[1],0]) slab(window[0],window[1],1.2,z,t);
}
module bezel(){
 difference(){
  union(){
   slab(196,120,5.5,21,2);
   translate([visible_center[0],visible_center[1],0]) slab(window[0]+3,window[1]+3,2.7,16.3,4.85);
  }
  opening(16,8);
  for(p=lid_xy()) pin(p,1.7,20.8,2.5);
 }
}
function seat(s,t)=[-24+s*cos(tilt)+t*sin(tilt),16-s*sin(tilt)+t*cos(tilt)];
module cheek(x){
 // Profile coordinates are (depth,height). Extrusion runs across the stand.
 translate([x,0,0]) rotate([90,0,90]) linear_extrude(12)
 polygon([[-44,0],[64,0],[64,5],seat(cradle_gap+6,56),seat(cradle_gap,56),
          seat(cradle_gap,0),seat(0,0),seat(0,8),seat(-4,8),[-44,5]]);
}
module stand(){
 union(){
  translate([-55,-44,0]) cube([110,108,5]);
  cheek(-55);cheek(43);
 }
}
module crop(){intersection(){children();translate([66,14,-1]) cube([39,51,26]);}}
module assembly(){
 color("#333943") back();
 color("#38cea4") diffuser();
 color("#252932") bezel();
 // Screen shown only in assembly preview.
 color("#374d5a") translate([visible_center[0],visible_center[1],0]) slab(164.8,99.9,1,14.9,0.5);
}
if(part=="assembly") assembly();
if(part=="back") back();
if(part=="diffuser") translate([0,0,21]) rotate([180,0,0]) diffuser();
if(part=="bezel") translate([0,0,23]) rotate([180,0,0]) bezel();
if(part=="stand") stand();
if(part=="test_back") crop() back();
if(part=="test_diffuser") translate([0,0,21]) rotate([180,0,0]) crop() diffuser();
if(part=="test_bezel") translate([0,0,23]) rotate([180,0,0]) crop() bezel();
