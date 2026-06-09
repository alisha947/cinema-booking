// Loader
window.addEventListener('load', function() {
    setTimeout(function() {
        document.querySelector('.loader-wrapper').classList.add('hidden');
    }, 800);
});

// Toast auto-dismiss
document.addEventListener('DOMContentLoaded', function() {
    const toasts = document.querySelectorAll('.toast-notification');
    toasts.forEach(function(toast) {
        setTimeout(function() {
            toast.style.opacity = '0';
            toast.style.transform = 'translateX(100%)';
            setTimeout(function() {
                toast.remove();
            }, 300);
        }, 4000);
    });
});

// Hero slideshow
document.addEventListener('DOMContentLoaded', function() {
    const slides = document.querySelectorAll('.hero-slide');
    if (slides.length > 0) {
        let currentSlide = 0;

        function showSlide(index) {
            slides.forEach(function(slide) {
                slide.classList.remove('active');
            });
            slides[index].classList.add('active');
        }

        function nextSlide() {
            currentSlide = (currentSlide + 1) % slides.length;
            showSlide(currentSlide);
        }

        setInterval(nextSlide, 4000);
    }
});

// Smooth scroll for anchor links
document.addEventListener('DOMContentLoaded', function() {
    document.querySelectorAll('a[href^="#"]').forEach(function(anchor) {
        anchor.addEventListener('click', function(e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });
});

// Navbar scroll effect
window.addEventListener('scroll', function() {
    const navbar = document.querySelector('.navbar');
    if (navbar) {
        if (window.scrollY > 50) {
            navbar.style.background = 'rgba(0, 0, 0, 0.98)';
        } else {
            navbar.style.background = 'linear-gradient(180deg, rgba(0,0,0,0.95) 0%, rgba(0,0,0,0.8) 100%)';
        }
    }
});

// Seat selection
document.addEventListener('DOMContentLoaded', function() {
    const seats = document.querySelectorAll('.seat.available');
    const selectedSeatsInput = document.getElementById('selected-seats-input');
    const selectedSeatsDisplay = document.getElementById('selected-seats-display');
    const seatCountDisplay = document.getElementById('seat-count');
    const totalPriceDisplay = document.getElementById('total-price');
    const pricePerSeat = parseInt(document.getElementById('price-per-seat')?.value || 400);
    const bookNowBtn = document.getElementById('book-now-btn');

    let selectedSeats = [];

    seats.forEach(function(seat) {
        seat.addEventListener('click', function() {
            const seatNum = this.getAttribute('data-seat');

            if (this.classList.contains('selected')) {
                this.classList.remove('selected');
                selectedSeats = selectedSeats.filter(function(s) { return s !== seatNum; });
            } else {
                this.classList.add('selected');
                selectedSeats.push(seatNum);
            }

            updateSummary();
        });
    });

    function updateSummary() {
        if (selectedSeatsInput) {
            selectedSeatsInput.value = selectedSeats.join(',');
        }

        if (selectedSeatsDisplay) {
            if (selectedSeats.length === 0) {
                selectedSeatsDisplay.innerHTML = '<span class="text-muted">No seats selected</span>';
            } else {
                selectedSeatsDisplay.innerHTML = selectedSeats.map(function(s) {
                    return '<span class="seat-tag">' + s + '</span>';
                }).join('');
            }
        }

        if (seatCountDisplay) {
            seatCountDisplay.textContent = selectedSeats.length;
        }

        if (totalPriceDisplay) {
            totalPriceDisplay.textContent = 'Rs. ' + (selectedSeats.length * pricePerSeat).toLocaleString();
        }

        if (bookNowBtn) {
            if (selectedSeats.length === 0) {
                bookNowBtn.disabled = true;
            } else {
                bookNowBtn.disabled = false;
            }
        }
    }
});

// Print ticket
function printTicket() {
    window.print();
}

// Download ticket as HTML
function downloadTicket() {
    const ticketContent = document.querySelector('.digital-ticket');
    if (ticketContent) {
        const htmlContent = ticketContent.outerHTML;
        const styleContent = document.querySelector('link[href*="main.css"]')?.outerHTML || '';
        const cssContent = Array.from(document.styleSheets)
            .map(function(sheet) {
                try {
                    return Array.from(sheet.cssRules || []).map(function(rule) {
                        return rule.cssText;
                    }).join('');
                } catch(e) {
                    return '';
                }
            }).join('');

        const fullDoc = '<!DOCTYPE html><html><head><meta charset="UTF-8"><title>CineBook Ticket</title>' +
            '<style>' + cssContent + '</style></head><body style="background:white;padding:20px;">' +
            htmlContent + '</body></html>';

        const blob = new Blob([fullDoc], { type: 'text/html' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'CineBook-Ticket.html';
        a.click();
        URL.revokeObjectURL(url);
    }
}

// Toast message helper
function showToast(message, type) {
    const container = document.querySelector('.toast-container');
    if (!container) return;

    const iconMap = {
        'success': 'fa-check-circle',
        'error': 'fa-exclamation-circle',
        'info': 'fa-info-circle'
    };

    const toast = document.createElement('div');
    toast.className = 'toast-notification ' + type;
    toast.innerHTML = '<div class="toast-content"><i class="fas ' + (iconMap[type] || iconMap.info) + '"></i><span>' + message + '</span></div><button type="button" class="toast-close">&times;</button>';
    container.appendChild(toast);

    setTimeout(function() {
        toast.style.opacity = '0';
        toast.style.transform = 'translateX(100%)';
        setTimeout(function() {
            toast.remove();
        }, 300);
    }, 4000);
}
