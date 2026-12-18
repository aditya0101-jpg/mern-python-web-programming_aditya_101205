// 1. Create an array with at least 4 student names
let students = ["Aarav", "Priya", "Rohan", "Sneha"];

// 2a. Print the list of students
console.log("Initial students:", students);

// 2b. Add a new student to the list
students.push("Vikram");
console.log("After adding a student:", students);

// 2c. Remove the first student from the list
students.shift();
console.log("After removing the first student:", students);

// 2d. Print the total number of students
console.log("Total number of students:", students.length);

// 2e. Display the last student in the list
console.log("Last student:", students[students.length - 1]);