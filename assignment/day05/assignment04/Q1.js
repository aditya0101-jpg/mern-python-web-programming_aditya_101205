
const student = {
    studentId: 101,
    fullName: "Aarav Sharma",
    email: "aarav.sharma@sunbeam.edu",
    course: "Full Stack Development",
    marks: [85, 78, 92, 88]
};


const jsonString = JSON.stringify(student);
console.log("JSON String:");
console.log(jsonString);


const parsedStudent = JSON.parse(jsonString);
console.log("Parsed JavaScript Object:");
console.log(parsedStudent);