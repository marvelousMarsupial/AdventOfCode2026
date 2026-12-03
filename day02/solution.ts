let input =  await Bun.file("input.txt").text();

input = 'r' + input;
input = input.slice(0, -1);

const locations = {
        ro: 1, ry: 2, rg: 3, rb: 4, rv: 5, rr: 6,
        oy: 1, og: 2, ob: 3, ov: 4, or: 5, oo: 6,
        yg: 1, yb: 2, yv: 3, yr: 4, yo: 5, yy: 6,
        gb: 1, gv: 2, gr: 3, go: 4, gy: 5, gg: 6,
        bv: 1, br: 2, bo: 3, by: 4, bg: 5, bb: 6,
        vr: 1, vo: 2, vy: 3, vg: 4, vb: 5, vv: 6
        }

let counter = 0;

for(let i = 0; i < input.length - 1; i++){
    counter += Number(locations[input[i] + input[i+1]]); 
}

console.log('Part One')
console.log(counter);

let newInput = "";
const patern = "rvbgyo";

for(let i of patern){
    let c = 0;
    for (const ch of input){
        if (ch == i) c++;
    }

    while(c > 0){
        newInput += i;
        c -= 1;
    }
}

input = newInput;
counter = 0;

for(let i = 0; i < input.length -1; i++){
    counter += Number(locations[input[i] + input[i+1]]); 
}

console.log("Part Two");
console.log(counter);
