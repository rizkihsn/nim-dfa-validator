document.addEventListener("DOMContentLoaded", () => {
    
    // Navbar Scroll Effect
    const navbar = document.querySelector('.navbar');
    if (navbar) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
        });
        
        // Initial check
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        }
    }

    // Input Validation & Character Counter
    const nimInput = document.querySelector("input[name='nim']");
    const charCounter = document.getElementById("char-counter");
    const warningMsg = document.getElementById("nim-warning");

    if (nimInput) {
        nimInput.addEventListener("input", function() {
            // Only allow digits
            this.value = this.value.replace(/[^0-9]/g, "");
            
            // Limit to 9 digits
            if (this.value.length > 9) {
                this.value = this.value.slice(0, 9);
            }

            const len = this.value.length;
            
            // Update counter
            if (charCounter) {
                charCounter.textContent = `${len} / 9 digit`;
                if (len === 9) {
                    charCounter.classList.remove('invalid');
                    charCounter.classList.add('valid');
                } else {
                    charCounter.classList.remove('valid');
                    charCounter.classList.add('invalid');
                }
            }

            // Update warning
            if (warningMsg) {
                if (len > 0 && len < 9) {
                    warningMsg.style.display = 'block';
                } else {
                    warningMsg.style.display = 'none';
                }
            }
        });
    }

    // Button Ripple Effect & Loading State
    const form = document.querySelector("form");
    const submitBtn = document.querySelector("button[type='submit']");
    
    if (form && submitBtn) {
        form.addEventListener("submit", function(e) {
            // Show loading state
            submitBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Memvalidasi...';
            submitBtn.classList.add('disabled');
        });
    }

    const buttons = document.querySelectorAll('.btn');
    buttons.forEach(btn => {
        btn.addEventListener('click', function(e) {
            let x = e.clientX - e.target.getBoundingClientRect().left;
            let y = e.clientY - e.target.getBoundingClientRect().top;
            
            let ripple = document.createElement('span');
            ripple.classList.add('ripple');
            ripple.style.left = x + 'px';
            ripple.style.top = y + 'px';
            this.appendChild(ripple);
            
            setTimeout(() => {
                ripple.remove();
            }, 600);
        });
    });

    // Confetti for Valid Result
    const validCard = document.querySelector('.status-card.valid');
    if (validCard && typeof confetti === 'function') {
        confetti({
            particleCount: 100,
            spread: 70,
            origin: { y: 0.6 },
            colors: ['#10B981', '#2563EB', '#FBBF24']
        });
    }

    // DFA Animation Logic
    const dfaStates = document.querySelectorAll('.dfa-state');
    const dfaArrows = document.querySelectorAll('.dfa-arrow');
    const isValid = document.getElementById('dfa-is-valid')?.value === 'true';

    if (dfaStates.length > 0) {
        let index = 0;
        
        function animateDFA() {
            if (index < dfaStates.length) {
                // Clear active from previous
                if (index > 0) {
                    dfaStates[index-1].classList.remove('active');
                    dfaStates[index-1].classList.add('passed');
                    
                    if (index - 1 < dfaArrows.length) {
                        dfaArrows[index-1].classList.add('passed');
                    }
                }

                // Add active to current
                dfaStates[index].classList.add('active');

                // If it's the last state and invalid
                if (index === dfaStates.length - 1 && !isValid) {
                    dfaStates[index].classList.remove('active');
                    dfaStates[index].classList.add('reject');
                }

                index++;
                setTimeout(animateDFA, 800);
            } else {
                // Finish animation
                if (isValid) {
                    dfaStates[dfaStates.length - 1].classList.remove('active');
                    dfaStates[dfaStates.length - 1].classList.add('passed');
                }
            }
        }

        // Start animation after a short delay
        setTimeout(animateDFA, 500);
    }
});