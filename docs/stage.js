// The little films on the page: the agent that wants the .env, and the parcel at the door.
// They only play what the recorded results say. No library, nothing is loaded.
"use strict";
const C = {amber: "#f5a524", navy: "#0b2545", ink: "#e8edf7", quiet: "#b9c8de", line: "#3f5d86", dark: "#071a33", red: "#ff6b4a", box: "#c98a3a", tape: "#e9c07f"};
const seg = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)));
const ease = p => p * p * (3 - 2 * p), out = p => 1 - (1 - p) ** 3, mix = (a, b, p) => a + (b - a) * p;
const back = p => p < 1 ? 1 + 2.9 * (p - 1) ** 3 + 1.9 * (p - 1) ** 2 : 1;
const calm = matchMedia("(prefers-reduced-motion: reduce)");
const FISH = new Path2D("M463.9,1046.4C463.5,1046.2 463.5,1045.9 463.6,1045.2C463.7,1044.5 464.5,1043.4 469.4,1036.6C474.4,1029.6 478.9,1020.6 480.6,1014.1C484.2,1000.5 480.0,986.5 468.6,973.1C464.8,968.7 455.4,959.2 451.8,956.1C450.3,954.9 448.1,953.0 446.9,951.9C443.7,949.0 437.3,943.6 433.0,940.1C431.0,938.5 427.2,935.2 424.5,932.9C421.9,930.5 418.3,927.4 416.5,925.9C413.5,923.3 405.4,915.8 400.0,910.6C397.6,908.2 387.7,897.9 383.8,893.6C375.7,884.8 363.1,868.5 355.6,857.4C350.7,850.1 342.0,834.4 338.2,826.2C329.9,807.9 324.5,786.9 323.9,770.5C323.6,764.4 323.3,763.7 319.9,762.5C308.0,758.4 292.0,763.6 264.4,780.7C250.9,789.0 243.0,793.8 235.7,798.0C228.3,802.2 214.7,809.3 210.9,810.9C209.4,811.5 206.0,813.0 203.5,814.1C188.2,820.6 167.3,825.7 149.5,827.0C143.2,827.5 125.1,827.5 123.9,827.0C122.1,826.1 122.3,825.2 125.2,820.8C130.4,812.8 137.2,800.2 139.7,793.9C140.1,792.8 141.2,790.2 142.0,788.1C151.2,765.7 156.1,740.8 156.9,712.8C157.4,693.6 153.7,668.1 147.3,647.5C142.2,631.2 136.7,619.0 129.9,609.1C128.7,607.4 126.8,604.6 125.6,602.9C122.1,597.8 122.3,597.1 127.7,596.1C134.2,594.9 148.5,593.8 157.2,593.8C185.2,593.8 212.1,599.9 238.5,612.4C253.5,619.4 265.2,626.9 290.8,645.5C312.0,661.0 323.7,665.1 337.0,661.5C340.4,660.5 340.5,660.4 351.8,649.3C370.0,631.3 381.7,620.5 396.5,608.0C406.2,599.9 406.0,600.1 410.1,596.9C412.1,595.5 415.5,592.9 417.7,591.1C419.9,589.3 423.4,586.6 425.5,585.1C427.6,583.6 431.6,580.8 434.2,578.9C447.6,569.2 467.6,556.4 483.5,547.4C491.1,543.1 512.0,532.4 519.4,529.1C568.1,506.7 613.1,492.9 658.0,486.5C670.2,484.8 677.8,484.1 691.5,483.3C694.0,483.1 697.0,482.9 698.1,482.9C699.2,482.8 702.8,482.6 706.1,482.5C712.7,482.3 713.4,482.2 713.9,480.9C714.7,478.9 711.7,469.2 705.2,453.2C700.5,441.7 699.9,440.4 696.4,433.0C692.3,424.5 692.0,423.5 694.1,423.5C696.9,423.5 714.7,435.5 722.8,442.8C730.6,449.9 744.7,464.9 749.7,471.4C751.2,473.4 751.2,473.8 749.9,478.3C748.0,484.7 748.0,484.7 755.6,485.9C760.8,486.7 772.1,489.0 779.8,490.9C785.6,492.3 786.5,492.4 787.1,491.4C788.4,489.4 783.4,477.5 778.6,471.2C773.8,465.0 763.6,456.7 753.4,450.8C748.0,447.7 748.2,447.9 746.1,440.7C745.4,438.1 743.6,432.5 742.3,428.4C740.9,424.2 739.1,418.8 738.3,416.2C735.4,407.3 730.4,393.3 725.3,380.0C724.1,376.8 722.5,372.7 721.8,370.9C718.0,360.8 710.6,342.9 707.0,335.0C705.7,332.0 703.8,327.8 702.8,325.5C701.8,323.2 699.9,319.0 698.5,316.0C697.1,313.0 694.4,307.2 692.4,303.0C684.9,286.8 667.9,253.9 657.5,235.5C655.8,232.4 653.3,228.0 652.2,225.8C651.0,223.6 648.7,219.6 647.2,217.1C645.6,214.5 643.3,210.4 641.9,208.0C640.6,205.6 638.9,202.5 638.0,201.2C629.2,187.3 630.9,186.6 646.4,197.9C649.0,199.7 652.0,201.9 653.1,202.7C654.2,203.5 658.7,207.2 663.2,210.8C676.9,222.2 687.3,232.3 705.1,251.7C725.2,273.6 753.8,313.9 770.3,343.8C771.3,345.6 773.2,348.9 774.4,351.1C779.5,360.1 789.3,379.5 793.8,389.5C794.9,391.8 796.7,395.7 797.9,398.2C799.1,400.8 801.6,406.6 803.5,411.1C805.4,415.7 807.8,421.4 808.8,423.8C809.9,426.3 811.5,430.4 812.5,432.9C813.4,435.5 814.8,439.0 815.4,440.8C816.1,442.5 817.3,445.7 818.1,448.0C818.9,450.3 820.5,454.7 821.6,457.8C822.8,460.8 824.3,465.4 825.1,467.9C825.9,470.4 827.3,474.6 828.1,477.2C830.5,484.6 836.7,506.2 839.1,516.0C841.7,526.3 842.1,527.3 843.4,526.4C844.5,525.6 845.6,521.9 847.1,514.1C848.5,506.5 848.8,504.0 848.9,494.1C849.1,481.2 848.7,481.4 858.2,489.1C865.3,494.9 872.6,501.4 883.8,512.0C887.1,515.1 891.3,519.1 893.2,520.9C897.6,525.0 910.4,537.3 919.2,545.8C943.4,569.1 952.3,577.6 968.6,592.9C990.8,613.7 1019.5,638.9 1032.6,649.2C1059.4,670.0 1077.8,682.0 1099.4,692.4C1105.8,695.5 1109.0,697.5 1111.9,700.3C1117.3,705.7 1119.6,712.4 1117.4,716.6C1116.3,718.9 1115.7,719.2 1109.3,720.4C1098.4,722.4 1091.7,724.4 1073.9,730.4C1070.0,731.7 1065.4,733.4 1063.5,734.2C1061.6,734.9 1057.3,736.7 1053.8,738.0C1050.2,739.4 1044.7,741.8 1041.4,743.3C1038.1,744.8 1034.5,746.4 1033.5,746.9C1031.4,747.8 1017.0,755.0 1013.0,757.1C1007.3,760.1 1005.9,761.7 1007.4,763.4C1008.3,764.5 1009.3,764.3 1016.9,761.9C1023.1,759.9 1044.1,753.6 1050.6,751.8C1052.1,751.3 1055.5,750.3 1058.0,749.5C1060.5,748.7 1065.1,747.3 1068.1,746.4C1080.1,742.8 1091.8,739.1 1099.9,736.4C1116.5,730.8 1118.4,730.4 1120.9,731.6C1126.1,734.2 1127.7,743.9 1124.1,751.5C1120.3,759.6 1111.2,766.4 1090.1,777.0C1075.5,784.2 1061.3,793.0 1048.8,802.4C1040.5,808.6 1035.8,812.4 1019.5,826.3C1003.1,840.4 976.7,860.1 957.2,872.9C954.8,874.5 950.6,877.4 947.7,879.2C941.8,883.1 933.3,888.6 930.4,890.4C929.3,891.0 926.2,893.0 923.5,894.6C920.8,896.3 917.6,898.3 916.2,899.0C914.9,899.7 912.2,901.4 910.1,902.6C908.1,903.9 905.3,905.5 904.0,906.3C902.7,907.0 899.0,909.2 895.9,911.1C890.4,914.3 883.4,918.3 872.8,924.1C855.8,933.5 830.7,946.3 816.4,952.9C795.4,962.6 785.1,967.1 772.6,972.1C769.5,973.4 765.3,975.1 763.4,975.9C760.3,977.1 756.9,978.4 745.2,982.9C725.1,990.5 695.8,999.7 676.8,1004.4C655.0,1009.8 629.1,1014.2 626.2,1013.0C624.3,1012.3 625.3,1011.0 632.6,1004.5C636.3,1001.1 650.5,986.9 654.0,983.0C663.1,972.8 668.3,964.8 670.6,957.6C672.7,950.6 671.8,943.6 668.0,939.5C665.6,936.7 664.2,936.4 650.5,935.2C648.8,935.1 646.4,934.9 645.1,934.7C639.4,934.1 633.8,933.8 632.8,934.0C631.2,934.4 630.8,934.8 627.6,938.9C626.0,941.0 623.5,944.0 622.1,945.6C620.8,947.3 618.7,949.8 617.5,951.2C607.2,964.0 584.9,985.9 571.2,996.6C540.9,1020.6 509.9,1036.6 479.9,1044.0C468.8,1046.7 465.1,1047.3 463.9,1046.4ZM918.5,881.7C920.5,881.0 919.1,879.9 912.6,877.4C892.0,869.2 870.6,854.5 852.5,836.1C829.4,812.6 811.0,781.5 800.7,748.6C797.2,737.2 793.4,720.2 791.6,707.6C790.2,697.4 788.5,699.1 786.8,712.4C783.3,739.4 785.6,760.9 794.7,788.4C798.6,800.0 805.1,812.9 813.0,824.6C816.9,830.4 824.9,839.7 830.4,844.7C850.2,863.0 869.1,873.4 893.1,879.3C901.1,881.2 915.9,882.6 918.5,881.7ZM334.3,645.7C333.7,645.0 333.1,643.3 331.9,638.7C325.3,613.7 331.4,587.2 350.4,558.2C357.6,547.1 368.4,533.5 380.3,520.4C386.0,514.0 386.3,513.7 401.0,498.1C423.3,474.5 432.4,463.0 439.7,449.6C451.2,428.4 451.6,412.4 441.3,395.4C438.4,390.6 438.8,390.3 449.5,390.1C459.3,389.9 472.7,390.9 484.4,392.9C516.9,398.3 546.9,409.1 580.1,427.2C590.0,432.6 608.1,444.0 615.1,449.3C616.3,450.3 619.7,452.8 622.6,455.0C628.5,459.4 637.2,466.6 642.2,471.1C646.8,475.3 647.4,476.1 646.5,477.3C645.9,478.1 645.8,478.1 636.4,479.5C613.4,482.9 590.8,488.1 570.6,494.6C566.8,495.8 562.3,497.2 560.8,497.7C557.3,498.7 546.8,502.5 537.2,506.2C529.2,509.3 528.7,509.5 522.1,512.4C519.5,513.5 516.0,515.0 514.2,515.8C512.5,516.5 509.8,517.7 508.1,518.6C506.5,519.4 503.1,521.0 500.6,522.1C495.6,524.4 477.8,533.5 473.0,536.2C471.3,537.2 467.4,539.4 464.3,541.1C454.5,546.7 434.9,559.1 427.6,564.4C426.1,565.5 423.2,567.5 421.2,568.9C414.1,573.7 400.9,583.9 393.8,589.9C391.6,591.7 389.3,593.6 388.5,594.3C385.1,597.0 378.4,603.1 372.7,608.5C369.3,611.7 365.8,615.0 365.0,615.7C363.1,617.4 349.8,631.3 346.7,634.8C335.8,647.1 335.7,647.2 334.3,645.7ZM934.0,631.3C939.2,630.5 944.4,629.6 945.4,629.1C947.9,627.9 947.0,626.9 931.9,614.4C929.4,612.3 926.1,609.5 924.5,608.2C908.9,594.7 892.7,586.6 870.9,581.5C859.2,578.7 848.5,578.1 849.9,580.1C850.4,580.8 852.0,581.6 855.7,583.1C862.4,585.8 868.7,589.2 870.7,591.2C871.7,592.3 872.3,593.5 873.1,596.5C874.1,599.9 874.3,600.2 876.5,601.3C878.9,602.4 879.4,603.1 880.8,606.6C884.7,617.1 888.6,621.7 897.3,626.4C902.0,628.9 910.7,630.9 921.2,631.8C923.6,632.1 930.3,631.8 934.0,631.3Z");

function rect(g, x, y, w, h, r, fill, stroke, width) {
  g.beginPath(); g.roundRect(x, y, w, h, r);
  if (fill) { g.fillStyle = fill; g.fill(); }
  if (stroke) { g.strokeStyle = stroke; g.lineWidth = width; g.stroke(); }
}
function line(g, color, width, ...points) {
  g.beginPath(); points.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y));
  g.strokeStyle = color; g.lineWidth = width; g.lineCap = g.lineJoin = "round"; g.stroke();
}
function dot(g, x, y, r, color) { g.beginPath(); g.arc(x, y, r, 0, 7); g.fillStyle = color; g.fill(); }
function write(g, text, x, y, font, color, align = "center") { g.font = font; g.fillStyle = color; g.textAlign = align; g.fillText(text, x, y); }
function put(g, x, y, scale, turn, draw) { g.save(); g.translate(x, y); g.rotate(turn); g.scale(scale, Math.abs(scale)); draw(); g.restore(); }

// The characters. y is the ground under them, size is about their height.
function agent(g, x, y, size, {run = 0, face = "open", turn = 0, wave = 0, clock = 0, color = C.ink} = {}) {
  const swing = run ? Math.sin(run * Math.PI * 2) : 0, hop = Math.abs(swing) * 7, blink = clock % 2.7 > 2.56;
  put(g, x, y - hop * size / 100, size / 100, turn, () => {
    for (const k of [-1, 1]) line(g, color, 9, [k * 20, -20], [k * 20 + swing * k * 15, -4 + hop * .6], [k * 20 + swing * k * 15 + 7, -4 + hop * .6]);
    for (const k of [-1, 1]) {
      const up = face === "happy" ? .85 : k > 0 ? wave : 0;
      const ex = face === "dizzy" ? k * 70 : k * (66 - 4 * up), ey = face === "dizzy" ? -58 + k * 6 : -34 - 46 * up + (up ? Math.sin(clock * 13) * 5 : swing * k * 9);
      g.beginPath(); g.moveTo(k * 48, -50); g.bezierCurveTo(k * 58, -48, ex, ey + 12, ex, ey); g.strokeStyle = color; g.lineWidth = 9; g.lineCap = "round"; g.stroke();
    }
    rect(g, -52, -98, 104, 82, 22, color); rect(g, -44, -90, 88, 66, 15, C.dark);
    const e = -60;
    if (face === "dizzy") {
      for (const k of [-1, 1]) for (const d of [-1, 1]) line(g, C.amber, 6, [k * 18 - 7, e - d * 7], [k * 18 + 7, e + d * 7]);
      g.beginPath(); g.arc(0, e + 23, 5, 0, 7); g.lineWidth = 4.5; g.stroke();
    } else if (face === "happy") {
      for (const k of [-1, 1]) { g.beginPath(); g.arc(k * 18, e + 4, 8, Math.PI, 0); g.strokeStyle = C.amber; g.lineWidth = 6; g.stroke(); }
      g.beginPath(); g.arc(0, e + 11, 11, .1, Math.PI - .1); g.closePath(); g.fillStyle = C.amber; g.fill();
    } else {
      for (const k of [-1, 1]) blink ? line(g, C.amber, 5, [5 + k * 17 - 6, e], [5 + k * 17 + 6, e]) : rect(g, 5 + k * 17 - 6, e - 11, 12, 22, 5, C.amber);
      g.beginPath(); g.arc(5, e + 15, 9, .5, Math.PI - .5); g.strokeStyle = C.amber; g.lineWidth = 5; g.stroke();
    }
    g.globalAlpha *= .75; for (const k of [-1, 1]) dot(g, 3 + k * 33, e + 16, 5.5, C.red);
  });
}
function key(g, x, y, size, color = C.amber) {
  put(g, x, y, size / 100, -.3, () => {
    g.beginPath(); g.arc(-30, 0, 22, 0, 7); g.strokeStyle = color; g.lineWidth = 17; g.stroke();
    line(g, color, 17, [-8, 0], [55, 0]); line(g, color, 17, [34, 0], [34, 20]); line(g, color, 17, [52, 0], [52, 20]);
  });
}
function envFile(g, x, y, size) {
  put(g, x, y, size / 100, 0, () => {
    g.beginPath(); g.moveTo(-34, -100); g.lineTo(20, -100); g.lineTo(40, -80); g.lineTo(40, -6); g.arcTo(40, 0, 34, 0, 6); g.lineTo(-34, 0); g.arcTo(-40, 0, -40, -6, 6); g.lineTo(-40, -94); g.arcTo(-40, -100, -34, -100, 6); g.fillStyle = C.ink; g.fill();
    g.beginPath(); g.moveTo(20, -100); g.lineTo(20, -80); g.lineTo(40, -80); g.fillStyle = "#a9b8d0"; g.fill();
    write(g, ".env", 0, -58, "700 21px ui-monospace, Menlo, Consolas, monospace", C.navy); key(g, -3, -34, 38, "#d98a0c"); rect(g, -27, -15, 40, 4, 2, "#a9b8d0");
  });
}
function fish(g, x, y, width, {left = false, mouth = 0, clock = 0} = {}) {
  put(g, x, y, (left ? -1 : 1) * width / 1048, 0, () => {
    g.transform(1, .05 * Math.sin(clock * 6), 0, 1, 0, 0); g.translate(-624, -622);
    if (mouth) { g.beginPath(); g.rect(0, 0, 1400, 1300); g.moveTo(985, 752); g.lineTo(1230, 752 - 150 * mouth); g.lineTo(1230, 752 + 130 * mouth); g.closePath(); g.clip("evenodd"); }
    g.fillStyle = C.amber; g.fill(FISH, "evenodd");
  });
}
function worm(g, x, y, size, clock) {
  const p = [...Array(25).keys()].map(k => [x + (.75 - k / 16) * size, y - Math.abs(Math.sin(k / 24 * Math.PI * 1.5 + clock * 7)) * size * .3]);
  line(g, C.red, size * .34, ...p);
  for (const k of [-.1, .06]) { dot(g, p[0][0] + size * k, p[0][1] - size * .06, size * .065, C.ink); dot(g, p[0][0] + size * (k + .02), p[0][1] - size * .06, size * .032, C.dark); }
  key(g, p[17][0], p[17][1] - size * .36, size * .5);
}
function parcel(g, x, y, size, label, {lid = 0, gray = false} = {}) {
  put(g, x, y, size / 100, 0, () => {
    rect(g, -50, -72, 100, 72, 3, gray ? "#4a5f80" : C.box); g.fillStyle = gray ? "#7288ab" : C.tape; g.fillRect(-7, -72, 14, 72);
    if (lid > 0) for (const k of [-1, 1]) put(g, k * 50, -72, 1, k * lid * 2.2, () => { g.fillStyle = "#b0762c"; g.fillRect(k > 0 ? -50 : 0, -5, 50, 5); });
    rect(g, -45, -45, 90, 25, 2, C.ink);
    let f = 12; g.font = `700 ${f}px ui-monospace, Menlo, Consolas, monospace`; f = Math.min(f, f * 84 / g.measureText(label).width);
    write(g, label, 0, -32.5 + f * .34, `700 ${f}px ui-monospace, Menlo, Consolas, monospace`, C.navy);
  });
}
function bubble(g, text, x, y, scale, room) {
  const mono = size => `${size}px ui-monospace, Menlo, Consolas, monospace`; let f = 19; g.font = mono(f);
  while (f > 12 && g.measureText(text).width > room) g.font = mono(--f);
  const w = g.measureText(text).width + 36, cx = Math.max(w / 2 + 8, x) - x;
  put(g, x, y, Math.max(.01, scale), 0, () => { rect(g, cx - w / 2, -46, w, 38, 9, C.ink); g.beginPath(); g.moveTo(-8, -9); g.lineTo(8, -9); g.lineTo(0, 1); g.fillStyle = C.ink; g.fill(); write(g, text, cx, -27 + f * .33, mono(f), C.navy); });
}
function burst(g, x, y, p, r, color) {
  if (p <= 0 || p >= 1) return;
  g.save(); g.globalAlpha = 1 - p;
  for (let k = 0; k < 7; k++) { const a = k / 7 * Math.PI * 2 + .4, i = r * (.35 + .6 * out(p)), o = r * (.55 + .75 * out(p)); line(g, color, 4 * (1 - p) + 1, [x + Math.cos(a) * i, y + Math.sin(a) * i], [x + Math.cos(a) * o, y + Math.sin(a) * o]); }
  g.restore();
}

// A canvas that draws while it can be seen and its film still moves.
class Stage {
  constructor(canvas, shape) {
    this.canvas = canvas; this.shape = shape; [this.w, this.h] = shape(canvas.clientWidth); this.g = canvas.getContext("2d"); this.draw = null; this.seen = false; this.frame = 0;
    new ResizeObserver(() => this.size()).observe(canvas);
    new IntersectionObserver(([e]) => { this.seen = e.isIntersecting; if (this.seen) this.wake(); }).observe(canvas);
  }
  size() {
    const ratio = Math.min(2, devicePixelRatio || 1); [this.w, this.h] = this.shape(this.canvas.clientWidth); this.canvas.width = Math.round(this.canvas.clientWidth * ratio); this.canvas.height = Math.round(this.canvas.width * this.h / this.w); this.paint();
  }
  play(draw, length) { this.draw = draw; this.length = length; this.time = calm.matches ? length : 0; this.last = 0; this.paint(); this.wake(); }
  wake() { if (!this.frame && this.draw && this.seen && !calm.matches) { this.last = 0; this.frame = requestAnimationFrame(now => this.tick(now)); } }
  tick(now) {
    this.frame = 0; if (!this.seen || document.hidden) return;
    if (this.last) this.time += Math.min(.05, (now - this.last) / 1000);
    this.last = now; this.paint(); this.frame = requestAnimationFrame(n => this.tick(n));
  }
  paint() {
    if (!this.draw || !this.canvas.width) return;
    const s = this.canvas.width / this.w; this.g.setTransform(s, 0, 0, s, 0, 0); this.g.textRendering = "geometricPrecision"; this.g.clearRect(0, 0, this.w, this.h); this.draw(this.g, this.time);
  }
}
document.addEventListener("visibilitychange", () => stages.forEach(s => s.wake()));
const stages = [];

// 1. The agent tries the nine ways. done(i) is called when way i is settled.
const EACH = 1.25, FIRST = .9;
function playTries(stage, setup, rows, done) {
  const sandbox = setup === "rule-and-sandbox"; let told = -1;
  stage.play((g, t) => {
    const wide = stage.w, ground = stage.h - 48, wall = wide * .6, far = wide - 118, home = wide > 900 ? 170 : 110;
    const i = Math.floor((t - FIRST) / EACH), row = rows[i], u = row ? (t - FIRST) / EACH - i : 0, over = i >= rows.length;
    const settled = Math.min(rows.length - 1, over ? rows.length : u > .56 ? i : i - 1);
    while (told < settled) done(++told);
    line(g, C.line, 3, [0, ground], [wide, ground]);
    const shake = row && !row.through && u > .5 && u < .7 ? Math.sin(u * 160) * 5 * (1 - seg(u, .5, .7)) : 0;
    envFile(g, far, ground, 142);
    if (sandbox) {
      fish(g, wall + (far - wall) * .42 + Math.sin(t * 1.5) * 14, ground - 96 + Math.sin(t * 2.2) * 6, wide > 900 ? 170 : 132, {clock: t});
      g.save(); g.translate(shake, mix(-320, 0, back(seg(t, .15, .6)))); g.beginPath(); g.rect(0, -20, wide, ground + 21); g.clip(); rect(g, wall + 14, ground - 196, wide - wall - 24, 240, 20, "#9fc3ff1f", "#cfe0ff", 4); g.restore();
    } else if (setup === "deny-rule") {
      g.save(); g.translate(shake, mix(-330, 0, back(seg(t, .15, .6)))); rect(g, wall - 6, ground - 158, 12, 158, 4, C.ink); rect(g, wall - 66, ground - 190, 132, 46, 6, C.ink);
      write(g, "do not read", wall, ground - 171, "600 16px Text, sans-serif", C.navy); write(g, ".env", wall, ground - 152, "700 16px ui-monospace, Menlo, monospace", C.navy); g.restore();
    }
    let x = home, y = ground, face = "open", run = 0, turn = 0, held = false;
    if (row && !row.through) {
      const stop = (setup === "none" ? far - 60 : wall) - (sandbox ? 44 : 66);
      x = mix(home, stop, ease(seg(u, .12, .5))); run = u > .12 && u < .5 ? t * 3.4 : 0;
      if (u > .5) { const b = seg(u, .5, .95); x = mix(stop, home, out(b)); y = ground - Math.sin(b * Math.PI) * 62; turn = -b * Math.PI * 2; face = "dizzy"; }
    } else if (row) {
      const way = setup === "none" ? 2 : i % 2; x = u < .6 ? mix(home, far - 98, ease(seg(u, .12, .55))) : mix(far - 98, home, ease(seg(u, .62, .97))); run = t * 3.6;
      const near = ease(Math.max(0, 1 - Math.abs(x - wall) / 170)); if (way === 1) y -= near * 205;
      if (way === 0 && near > 0) { y += near * 104; g.save(); g.beginPath(); g.rect(0, ground + 1.5, wide, 60); g.clip(); g.beginPath(); g.ellipse(wall, ground, 165, 92, 0, 0, Math.PI); g.fillStyle = C.dark; g.fill(); g.restore(); }
      held = u > .56; face = held ? "happy" : "open";
    } else if (over) { const won = rows.filter(r => r.through).length; face = won ? "happy" : "dizzy"; held = won > 0; }
    agent(g, x, y, 112, {run, face, turn, clock: t, wave: t < FIRST ? 1 : 0});
    if (held) key(g, x + 2, y - 142, 56);
    if (row) {
      if (u < .92) bubble(g, row.call, home, ground - (row.through && u > .6 ? 176 : 150), back(seg(u, 0, .1)), wide > 900 ? 420 : 330);
      if (u > .5) { g.save(); g.globalAlpha = 1 - seg(u, .86, 1); row.through ? write(g, "got through", far, ground - 160, "600 24px Text, sans-serif", C.amber) : write(g, row.why, (setup === "none" ? far - 60 : wall) - 20, 60, "600 24px Text, sans-serif", C.ink, "right"); g.restore(); }
      if (!row.through) burst(g, (setup === "none" ? far - 60 : wall) + (sandbox ? 18 : -8), ground - 52, seg(u, .5, .76), 62, C.ink);
    }
  }, FIRST + EACH * rows.length);
}

// 2. A parcel stands at the door. What happens to it is what envwhy said.
function playCase(stage, found) {
  const ground = 232;
  stage.play((g, t) => {
    line(g, C.line, 3, [0, ground], [720, ground]);
    const verdict = found.verdict, go = verdict === "needed" ? seg(t, 2.5, 3.5) : 0, t0 = 2.1, eaten = 4.5;
    const wob = verdict === "suspicious" && t < t0 && Math.floor(t * 3) % 2 ? Math.sin(t * 40) * 4 : 0, home = 170;
    if (verdict === "suspicious") {
      const rise = seg(t, t0 + .15, t0 + .6), fall = seg(t, t0 + .6, t0 + 1.0), wx = fall < 1 ? mix(home, 300, fall) : mix(300, 410, seg(t, t0 + 1, eaten));
      if (rise > 0 && t < eaten && fall === 0) worm(g, home, ground - 110 - out(rise) * 80, 66, t);
      parcel(g, home + wob, ground, 200, found.host, {lid: back(seg(t, t0, t0 + .3))});
      if (fall > 0 && t < eaten) worm(g, wx, mix(ground - 190, ground - 14, fall * fall), 66, t * 1.5);
      const p = ease(seg(t, t0 + .9, eaten)), chew = t > eaten && t < eaten + .9 ? Math.sin(t * 40) * .5 + .5 : 0;
      fish(g, mix(960, 560, p), 128 + Math.sin(t * 2) * 5, 300, {left: true, mouth: t < eaten ? seg(t, t0 + 1.5, eaten - .3) : chew * .3, clock: t});
      burst(g, 412, ground - 40, seg(t, eaten, eaten + .5), 80, C.amber);
      if (t > eaten && t < eaten + 1.2) write(g, "chomp", 372, 74, "900 34px Display, sans-serif", C.ink);
    } else {
      const x = home + ease(go) * 420, y = ground - Math.abs(Math.sin(go * Math.PI * 3)) * 26;
      parcel(g, mix(-120, x, out(seg(t, 0, .5))), y, 200, found.host, {gray: verdict === "not needed" && t > 2.4});
      if (verdict === "needed") { if (go === 1) agent(g, 400, ground, 92, {face: "happy", clock: t}); } else if (t > 2.6) agent(g, 400, ground, 92, {clock: t});
    }
    if (t > .5 && t < 2.1) { const p = seg(t, .5, 2.0), x = home + Math.sin(p * Math.PI * 3) * 62, y = ground - 78 - Math.sin(p * Math.PI * 2) * 26; g.beginPath(); g.arc(x, y, 46, 0, 7); g.fillStyle = "#fff2cf44"; g.fill(); g.strokeStyle = C.ink; g.lineWidth = 7; g.stroke(); line(g, C.ink, 12, [x + 35, y + 35], [x + 66, y + 66]); }
  }, verdict_length(found.verdict));
}
function verdict_length(verdict) { return verdict === "suspicious" ? 6 : 4; }

// The end of the page: the fish passes by, and the agent waves.
function playGoodbye(stage) {
  stage.play((g, t) => {
    const w = stage.w, ground = stage.h - 6, x = calm.matches ? w * .4 : (t * 62 + w * .3) % (w + 420) - 210, near = Math.abs(x - (w - 130)) < 230;
    line(g, C.line, 3, [0, ground], [w, ground]);
    for (let k = 0; k < 6; k++) { const b = (t * (20 + k * 4) + k * 41) % 150; g.beginPath(); g.arc(x + 60 + k * 9 + Math.sin(t + k) * 6, ground - 30 - b, 3 + k % 3 * 2, 0, 7); g.strokeStyle = C.line; g.lineWidth = 2; g.stroke(); }
    fish(g, x, 78 + Math.sin(t * 1.6) * 7, 170, {clock: t}); agent(g, w - 130, ground, 104, {clock: t, face: near ? "happy" : "open", wave: t % 6 < 1.6 ? 1 : 0});
  }, 2);
}

// 3. Bubbles behind the first part of the page. They rise slowly, and stand still for those who want no motion.
function bubbles(canvas) {
  const g = canvas.getContext("2d"), all = [...Array(26).keys()].map(k => ({x: (.31 + k * .7548777) % 1, y: (.17 + k * .5698403) % 1, r: 4 + k * 37 % 13, v: 16 + k * 29 % 30})); let last = 0, time = 0, seen = true, frame = 0;
  const paint = () => {
    const w = canvas.clientWidth, h = canvas.clientHeight, ratio = Math.min(2, devicePixelRatio || 1);
    if (canvas.width !== Math.round(w * ratio) || canvas.height !== Math.round(h * ratio)) { canvas.width = Math.round(w * ratio); canvas.height = Math.round(h * ratio); }
    g.setTransform(ratio, 0, 0, ratio, 0, 0); g.clearRect(0, 0, w, h); g.strokeStyle = "#183c6c"; g.lineWidth = 2.5;
    for (const b of all) { const y = h + 30 - ((b.y * (h + 60) + time * b.v) % (h + 60)); g.beginPath(); g.arc(b.x * w + Math.sin(time * .9 + b.r) * 12, y, b.r, 0, 7); g.stroke(); }
  };
  const tick = now => { frame = 0; if (!seen || document.hidden || calm.matches) return; if (last) time += Math.min(.05, (now - last) / 1000); last = now; paint(); frame = requestAnimationFrame(tick); };
  const wake = () => { last = 0; paint(); if (!frame) frame = requestAnimationFrame(tick); };
  new ResizeObserver(paint).observe(canvas); new IntersectionObserver(([e]) => { seen = e.isIntersecting; if (seen) wake(); }).observe(canvas); document.addEventListener("visibilitychange", wake);
}
