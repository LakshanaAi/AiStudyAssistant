// -------- SECTION NAVIGATION --------

function showSection(id){

let sections = document.querySelectorAll(".section");

sections.forEach(function(s){
s.classList.remove("active");
});

document.getElementById(id).classList.add("active");

}



// -------- QUIZ ANSWER CHECK --------

function checkAnswer(element, correct){

let selected = element.innerText.trim().toLowerCase();
let answer = correct.trim().toLowerCase();

if(selected === answer){

element.style.background = "green";
alert("Correct ✅");

}else{

element.style.background = "red";
alert("Wrong ❌\nCorrect answer: " + correct);

}

}



// -------- FOCUS TIMER --------

let time = 25 * 60;
let interval = null;
let distractions = 0;

function startFocus(){

if(interval !== null) return;

interval = setInterval(function(){

let min = Math.floor(time / 60);
let sec = time % 60;

document.getElementById("timer").innerText =
min + ":" + (sec < 10 ? "0" + sec : sec);

time--;

if(time < 0){

clearInterval(interval);
interval = null;
alert("Focus session complete!");

}

},1000);

}



function pauseTimer(){

alert("pause clicked");

clearInterval(interval);
interval = null;

}


function resetTimer(){

clearInterval(interval);
interval = null;

time = 25 * 60;

document.getElementById("timer").innerText = "25:00";

}



// -------- DISTRACTION TRACKER --------

document.addEventListener("visibilitychange", function(){

if(document.hidden){

distractions++;
document.getElementById("distraction-count").innerText = distractions;

}

});



// -------- RESTORE LAST SECTION --------

window.onload = function(){

let section = "{{ section }}";

if(section){
showSection(section);
}
};