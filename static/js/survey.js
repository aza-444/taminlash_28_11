// Survey Questions - loaded from database
let surveyQuestions = [];

let currentStep = 1;
let surveyAnswers = {};

function showSurveyQuestion() {
    const question = surveyQuestions[currentStep - 1];
    const surveyQuestion = document.getElementById('surveyQuestion');
    const surveyButtons = document.querySelector('.survey-buttons');
    const currentStepEl = document.getElementById('currentStep');
    
    if (!surveyQuestion || !surveyButtons) return;
    
    currentStepEl.textContent = currentStep;
    surveyQuestion.innerHTML = `<h4>${question.question}</h4>`;
    
    surveyButtons.innerHTML = '';
    
    if (question.type === 'yes_no') {
        const btn1 = document.createElement('button');
        btn1.className = 'btn btn-primary';
        btn1.textContent = 'Ha';
        btn1.addEventListener('click', function(e) {
            e.preventDefault();
            surveyAnswer('Ha');
        });
        surveyButtons.appendChild(btn1);
        
        const btn2 = document.createElement('button');
        btn2.className = 'btn btn-outline';
        btn2.textContent = "Yo'q";
        btn2.addEventListener('click', function(e) {
            e.preventDefault();
            surveyAnswer("Yo'q");
        });
        surveyButtons.appendChild(btn2);
    } else if (question.type === 'rating') {
        question.answers.forEach(answer => {
            const btn = document.createElement('button');
            btn.className = 'btn btn-outline';
            btn.textContent = answer;
            btn.type = 'button';
            btn.addEventListener('click', function(e) {
                e.preventDefault();
                surveyAnswer(answer);
            });
            surveyButtons.appendChild(btn);
        });
    } else if (question.type === 'text') {
        const textarea = document.createElement('textarea');
        textarea.id = 'surveyText';
        textarea.className = 'survey-textarea';
        textarea.placeholder = 'Fikr-mulohaza kiriting...';
        textarea.rows = 5;
        surveyButtons.appendChild(textarea);
        
        const btn = document.createElement('button');
        btn.className = 'btn btn-primary';
        btn.textContent = 'Yuborish';
        btn.type = 'button';
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const text = textarea.value.trim();
            surveyAnswer(text || 'no_text');
        });
        surveyButtons.appendChild(btn);
    }
    
    updateNavButtons();
}

function surveyAnswer(answer) {
    surveyAnswers[currentStep] = answer;
    
    // Send to backend
    fetch('/contact/survey/submit/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCookie('csrftoken')
        },
        body: JSON.stringify({
            step: currentStep,
            answer: answer
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            console.log(`Step ${currentStep} saved successfully`);
            if (currentStep < 8) {
                surveyNext();
            } else {
                showSurveyComplete();
            }
        }
    })
    .catch(error => console.error('Error:', error));
}

function surveyNext() {
    if (currentStep < 8 && surveyAnswers[currentStep]) {
        currentStep++;
        showSurveyQuestion();
    } else if (currentStep < 8) {
        alert("Iltimos, savollarga javob bering!");
    }
}

function surveyPrev() {
    if (currentStep > 1) {
        currentStep--;
        showSurveyQuestion();
    }
}

function updateNavButtons() {
    const navButtons = document.querySelector('.survey-nav');
    if (!navButtons) return;
    
    navButtons.innerHTML = '';
    
    if (currentStep > 1) {
        const btnPrev = document.createElement('button');
        btnPrev.className = 'btn btn-outline';
        btnPrev.textContent = 'Orqaga';
        btnPrev.type = 'button';
        btnPrev.addEventListener('click', function(e) {
            e.preventDefault();
            surveyPrev();
        });
        navButtons.appendChild(btnPrev);
    }
    
    if (currentStep < 8) {
        const btnNext = document.createElement('button');
        btnNext.className = 'btn btn-primary';
        btnNext.textContent = 'Keyingi';
        btnNext.type = 'button';
        btnNext.addEventListener('click', function(e) {
            e.preventDefault();
            surveyNext();
        });
        navButtons.appendChild(btnNext);
    }
}

function showSurveyComplete() {
    const surveyBox = document.querySelector('.survey-box');
    if (!surveyBox) return;
    
    const completeDiv = document.createElement('div');
    completeDiv.style.textAlign = 'center';
    completeDiv.style.padding = '40px';
    completeDiv.style.background = '#f0f7ff';
    completeDiv.style.borderRadius = '8px';
    
    completeDiv.innerHTML = '<h3>So\'rovnoma tugallandi!</h3><p>Sizning fikr-mulohazalaringiz uchun tashakkur!</p>';
    
    const reloadBtn = document.createElement('button');
    reloadBtn.className = 'btn btn-primary';
    reloadBtn.textContent = 'Boshidan boshlash';
    reloadBtn.addEventListener('click', function(e) {
        e.preventDefault();
        location.reload();
    });
    
    completeDiv.appendChild(reloadBtn);
    surveyBox.innerHTML = '';
    surveyBox.appendChild(completeDiv);
}

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Initialize survey when page loads
document.addEventListener('DOMContentLoaded', function() {
    const surveyQuestion = document.getElementById('surveyQuestion');
    if (surveyQuestion) {
        // Fetch survey questions from API
        fetch('/api/survey-questions/')
            .then(response => response.json())
            .then(data => {
                if (data.success && data.questions) {
                    surveyQuestions = data.questions;
                    showSurveyQuestion();
                }
            })
            .catch(error => {
                console.error('Error loading survey questions:', error);
                // Fallback to default questions if API fails
                surveyQuestions = [
                    { step: 1, question: "Siz \"Issiqlik elektr stansiyalari\" AJ tomonidan o'tkazilayotgan so'rovnomada ishtirok etmoqchimisiz?", answers: ["Ha", "Yo'q"], type: "yes_no" },
                    { step: 2, question: "Saytda ma'lumot topishingiz qanday?", answers: ["Juda yaxshi", "Yaxshi", "O'rtacha", "Yomon"], type: "rating" },
                    { step: 3, question: "Saytning dizayni sizga qanday ko'rinadi?", answers: ["Juda yaxshi", "Yaxshi", "O'rtacha", "Yomon"], type: "rating" },
                    { step: 4, question: "Saytda kerakli ma'lumotni osonlikcha topdingizmi?", answers: ["Juda osonlikcha", "Osonlikcha", "O'rtacha", "Qiyinlikcha"], type: "rating" },
                    { step: 5, question: "Biz qanday sohada yaxshi ishlayapti?", answers: ["Juda yaxshi", "Yaxshi", "O'rtacha", "Yomon"], type: "rating" },
                    { step: 6, question: "Biz qanday sohada yaxshilashdirish kerak?", answers: ["Ma'lumotlar", "Dizayn", "Imkoniyatlar", "Boshqalar"], type: "rating" },
                    { step: 7, question: "Sizning umumiy baholash qanday?", answers: ["5 - Juda yaxshi", "4 - Yaxshi", "3 - O'rtacha", "2 - Yomon", "1 - Juda yomon"], type: "rating" },
                    { step: 8, question: "Qo'shimcha fikr-mulohazalaringiz bormi?", answers: [], type: "text" }
                ];
                showSurveyQuestion();
            });
    }
});
