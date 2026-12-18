// Function with a default parameter radius = 1
function calculateArea(radius = 1) {
  let area = Math.PI * radius * radius;
  return area;
}

// Calling with no argument (uses default radius = 1)
console.log("Default Area (radius = 1):", calculateArea());

// Calling with a custom radius
console.log("Area (radius = 5):", calculateArea(5));