let marks = [35, 67, 82, 49, 90, 58];

// 1. Create a new array containing marks of students who have passed (marks >= 50)
let passedMarks = marks.filter(mark => mark >= 50);
console.log("Passed marks:", passedMarks);

// 2. Create a new array that converts marks into percentage format
let percentageMarks = marks.map(mark => `${mark}%`);
console.log("Percentage format:", percentageMarks);

// 3. Check and display whether any student has scored above 85
let hasTopper = marks.some(mark => mark > 85);
console.log("Did any student score above 85?", hasTopper);