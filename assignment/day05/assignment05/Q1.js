// 1. Declaring variables of different data types
let age = 22;                                // Number
let userName = "Aarav Sharma";               // String
let isStudent = true;                        // Boolean
let notAssigned;                             // Undefined
let emptyValue = null;                       // Null
let person = { name: "Aarav", age: 22 };     // Object
let colors = ["Red", "Green", "Blue"];       // Array

// 2. Printing values and their types using typeof
console.log("Number:", age, "| Type:", typeof age);
console.log("String:", userName, "| Type:", typeof userName);
console.log("Boolean:", isStudent, "| Type:", typeof isStudent);
console.log("Undefined:", notAssigned, "| Type:", typeof notAssigned);
console.log("Null:", emptyValue, "| Type:", typeof emptyValue);
console.log("Object:", person, "| Type:", typeof person);
console.log("Array:", colors, "| Type:", typeof colors);
console.log("Is Array check:", Array.isArray(colors));