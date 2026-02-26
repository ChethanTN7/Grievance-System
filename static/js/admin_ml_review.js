// Admin ML Review JavaScript

let allComplaints = [];
let currentFilter = 'all';

// Load data on page load
document.addEventListener('DOMContentLoaded', function() {
    loadMLStats();
    loadComplaintsNeedingReview();
    loadAllComplaints();
    checkForNotifications();
    
    // Check for notifications every 30 seconds
    setInterval(checkForNotifications, 30000);
    
    // Setup review form submission
    document.getElementById('review-form').addEventListener('submit', handleReviewSubmit);
});

// Load ML statistics
async function loadMLStats() {
    try {
        const response = await fetch('/api/admin/ml_stats');
        const data = await response.json();
        
        document.getElementById('ml-accuracy').textContent = data.accuracy.toFixed(1) + '%';
        document.getElementById('training-samples').textContent = data.total_feedbacks;
        document.getElementById('total-reviewed').textContent = data.total_reviewed;
        document.getElementById('total-corrected').textContent = data.total_corrected;
    } catch (error) {
        console.error('Error loading ML stats:', error);
    }
}

// Load complaints needing review
async function loadComplaintsNeedingReview() {
    try {
        const response = await fetch('/api/admin/complaints_needing_review');
        const data = await response.json();
        
        document.getElementById('review-count').textContent = data.count;
        
        const container = document.getElementById('complaints-review-list');
        
        if (data.count === 0) {
            container.innerHTML = '<p class="text-center" style="padding: 2rem; color: #6b7280;">✓ No complaints need review at this time</p>';
            return;
        }
        
        container.innerHTML = data.complaints.map(complaint => createComplaintReviewCard(complaint)).join('');
    } catch (error) {
        console.error('Error loading complaints needing review:', error);
        document.getElementById('complaints-review-list').innerHTML = 
            '<p class="text-center" style="color: #ef4444;">Error loading complaints</p>';
    }
}

// Create complaint review card HTML
function createComplaintReviewCard(complaint) {
    const confidenceClass = complaint.ml_confidence < 0.5 ? 'low-confidence' : 
                           complaint.ml_confidence < 0.7 ? 'medium-confidence' : 'high-confidence';
    
    const confidenceBadgeClass = complaint.ml_confidence < 0.5 ? 'confidence-low' : 
                                 complaint.ml_confidence < 0.7 ? 'confidence-medium' : 'confidence-high';
    
    const confidencePercent = (complaint.ml_confidence * 100).toFixed(0);
    
    // Determine which text to display
    const hasTranslation = complaint.text_translated && complaint.original_language && complaint.original_language !== 'en';
    const displayText = hasTranslation ? complaint.text_translated : complaint.text;
    const textLabel = hasTranslation ? `<span style="font-size: 0.75rem; color: #6b7280;">(Translated from ${getLanguageName(complaint.original_language)})</span>` : '';
    
    return `
        <div class="complaint-review-card ${confidenceClass}">
            <div class="complaint-header">
                <span class="complaint-id">${complaint.complaint_id}</span>
                <span class="confidence-badge ${confidenceBadgeClass}">
                    ${confidencePercent}% Confidence
                </span>
            </div>
            
            <div class="complaint-text">
                ${textLabel}
                ${displayText.substring(0, 200)}${displayText.length > 200 ? '...' : ''}
            </div>
            
            <div class="classification-info">
                <div class="info-item">
                    <span class="info-label">Category</span>
                    <span class="info-value">${complaint.category}</span>
                </div>
                <div class="info-item">
                    <span class="info-label">Priority</span>
                    <span class="info-value">${complaint.priority}</span>
                </div>
                <div class="info-item">
                    <span class="info-label">Method</span>
                    <span class="info-value">${complaint.classification_method}</span>
                </div>
                <div class="info-item">
                    <span class="info-label">Location</span>
                    <span class="info-value">${complaint.location}</span>
                </div>
            </div>
            
            <div class="review-actions">
                <button class="btn btn-primary" onclick="openReviewModal('${complaint.complaint_id}')">
                    🔍 Review & Correct
                </button>
                <button class="btn btn-secondary" onclick="markAsReviewed('${complaint.complaint_id}', true)">
                    ✓ Mark as Correct
                </button>
            </div>
        </div>
    `;
}

// Load all complaints
async function loadAllComplaints() {
    try {
        const response = await fetch('/api/admin/all_complaints');
        const data = await response.json();
        
        allComplaints = data.complaints;
        displayComplaints(allComplaints);
    } catch (error) {
        console.error('Error loading all complaints:', error);
        document.getElementById('all-complaints-tbody').innerHTML = 
            '<tr><td colspan="8" class="text-center" style="color: #ef4444;">Error loading complaints</td></tr>';
    }
}

// Display complaints in table
function displayComplaints(complaints) {
    const tbody = document.getElementById('all-complaints-tbody');
    
    if (complaints.length === 0) {
        tbody.innerHTML = '<tr><td colspan="8" class="text-center">No complaints found</td></tr>';
        return;
    }
    
    tbody.innerHTML = complaints.map(complaint => {
        const confidencePercent = complaint.ml_confidence ? (complaint.ml_confidence * 100).toFixed(0) : 'N/A';
        const confidenceClass = complaint.ml_confidence < 0.5 ? 'confidence-low' : 
                               complaint.ml_confidence < 0.7 ? 'confidence-medium' : 'confidence-high';
        
        const statusClass = complaint.status === 'Resolved' ? 'status-resolved' : 
                           complaint.status === 'In Progress' ? 'status-in-progress' : 'status-pending';
        
        const reviewStatus = complaint.reviewed_by ? '✓ Reviewed' : 
                            complaint.needs_review ? '⚠️ Needs Review' : '-';
        
        // Determine which text to display
        const hasTranslation = complaint.text_translated && complaint.original_language && complaint.original_language !== 'en';
        const displayText = hasTranslation ? complaint.text_translated : complaint.text;
        const langBadge = hasTranslation ? `<span style="font-size: 0.7rem; color: #6b7280; display: block;">(${getLanguageName(complaint.original_language)})</span>` : '';
        
        return `
            <tr>
                <td><strong>${complaint.complaint_id}</strong></td>
                <td style="max-width: 300px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">
                    ${langBadge}
                    ${displayText.substring(0, 100)}${displayText.length > 100 ? '...' : ''}
                </td>
                <td>${complaint.category}</td>
                <td><span class="priority-badge priority-${complaint.priority.toLowerCase()}">${complaint.priority}</span></td>
                <td><span class="confidence-badge ${confidenceClass}">${confidencePercent}%</span></td>
                <td>${complaint.classification_method || 'N/A'}</td>
                <td>${reviewStatus}</td>
                <td>
                    <button class="btn btn-sm btn-primary" onclick="openReviewModal('${complaint.complaint_id}')">
                        Review
                    </button>
                </td>
            </tr>
        `;
    }).join('');
}

// Open review modal
async function openReviewModal(complaintId) {
    try {
        // Try to find complaint in allComplaints first
        let complaint = allComplaints.find(c => c.complaint_id === complaintId);
        
        // If not found, fetch from API
        if (!complaint) {
            const response = await fetch(`/api/admin/complaints_needing_review`);
            const data = await response.json();
            complaint = data.complaints.find(c => c.complaint_id === complaintId);
        }
        
        if (!complaint) {
            alert('Complaint not found');
            return;
        }
        
        // Populate modal
        document.getElementById('modal-complaint-id').textContent = complaint.complaint_id;
        document.getElementById('modal-location').textContent = complaint.location || 'N/A';
        document.getElementById('modal-current-category').textContent = complaint.category;
        document.getElementById('modal-current-priority').textContent = complaint.priority;
        document.getElementById('modal-confidence').textContent = complaint.ml_confidence ? 
            (complaint.ml_confidence * 100).toFixed(0) + '%' : 'N/A';
        document.getElementById('modal-method').textContent = complaint.classification_method || 'N/A';
        
        // Handle original and translated text
        const hasTranslation = complaint.text_translated && complaint.original_language && complaint.original_language !== 'en';
        
        if (hasTranslation) {
            // Show both original and translated
            document.getElementById('single-text-section').style.display = 'none';
            document.getElementById('original-text-section').style.display = 'block';
            document.getElementById('translated-text-section').style.display = 'block';
            
            document.getElementById('modal-original-text').textContent = complaint.text;
            document.getElementById('modal-translated-text').textContent = complaint.text_translated;
            document.getElementById('modal-original-lang').textContent = getLanguageName(complaint.original_language);
        } else {
            // Show single text only
            document.getElementById('single-text-section').style.display = 'block';
            document.getElementById('original-text-section').style.display = 'none';
            document.getElementById('translated-text-section').style.display = 'none';
            
            document.getElementById('modal-complaint-text').textContent = complaint.text;
        }
        
        // Set form values
        document.getElementById('review-complaint-id').value = complaint.complaint_id;
        document.getElementById('corrected-category').value = complaint.category;
        document.getElementById('corrected-priority').value = complaint.priority;
        document.getElementById('feedback-text').value = '';
        
        // Show modal
        document.getElementById('reviewModal').classList.add('show');
    } catch (error) {
        console.error('Error loading complaint details:', error);
        alert('Error loading complaint details');
    }
}

// Helper function to get language name
function getLanguageName(code) {
    const languages = {
        'en': 'English',
        'hi': 'Hindi',
        'kn': 'Kannada',
        'te': 'Telugu',
        'ta': 'Tamil',
        'ml': 'Malayalam',
        'mr': 'Marathi',
        'gu': 'Gujarati',
        'bn': 'Bengali',
        'pa': 'Punjabi'
    };
    return languages[code] || code.toUpperCase();
}

// Close review modal
function closeReviewModal() {
    document.getElementById('reviewModal').classList.remove('show');
}

// Handle review form submission
async function handleReviewSubmit(e) {
    e.preventDefault();
    
    const complaintId = document.getElementById('review-complaint-id').value;
    const category = document.getElementById('corrected-category').value;
    const priority = document.getElementById('corrected-priority').value;
    const feedback = document.getElementById('feedback-text').value;
    
    try {
        const response = await fetch(`/api/admin/review_complaint/${complaintId}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                category: category,
                priority: priority,
                feedback: feedback
            })
        });
        
        const result = await response.json();
        
        if (result.success) {
            alert('✓ Review submitted successfully!' + 
                  (result.classification_changed ? '\n\nML model has been updated with your feedback.' : ''));
            closeReviewModal();
            
            // Reload all data
            loadMLStats();
            loadComplaintsNeedingReview();
            loadAllComplaints();
        } else {
            alert('Error: ' + result.error);
        }
    } catch (error) {
        console.error('Error submitting review:', error);
        alert('Error submitting review. Please try again.');
    }
}

// Mark complaint as reviewed without changes
async function markAsReviewed(complaintId, isCorrect) {
    try {
        // Get current classification
        const response = await fetch(`/api/admin/complaints_needing_review`);
        const data = await response.json();
        const complaint = data.complaints.find(c => c.complaint_id === complaintId);
        
        if (!complaint) {
            alert('Complaint not found');
            return;
        }
        
        // Submit review with same classification
        const reviewResponse = await fetch(`/api/admin/review_complaint/${complaintId}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                category: complaint.category,
                priority: complaint.priority,
                feedback: 'Classification confirmed as correct by admin'
            })
        });
        
        const result = await reviewResponse.json();
        
        if (result.success) {
            alert('✓ Complaint marked as reviewed');
            loadMLStats();
            loadComplaintsNeedingReview();
            loadAllComplaints();
        }
    } catch (error) {
        console.error('Error marking as reviewed:', error);
        alert('Error marking complaint as reviewed');
    }
}

// Check for new notifications
async function checkForNotifications() {
    try {
        const response = await fetch('/api/admin/notifications');
        const data = await response.json();
        
        if (data.count > 0) {
            showNotificationPopup(data.notifications);
        }
    } catch (error) {
        console.error('Error checking notifications:', error);
    }
}

// Show notification popup
function showNotificationPopup(notifications) {
    const popup = document.getElementById('notificationPopup');
    const list = document.getElementById('notification-list');
    
    list.innerHTML = notifications.map(notif => `
        <div class="notification-item ${notif.is_read ? '' : 'unread'}" 
             onclick="handleNotificationClick(${notif.id}, '${notif.complaint_id}')">
            <div style="font-weight: 600; margin-bottom: 0.5rem;">${notif.message}</div>
            <div style="font-size: 0.875rem; color: #6b7280;">
                ${new Date(notif.created_at).toLocaleString()}
            </div>
        </div>
    `).join('');
    
    popup.classList.remove('hidden');
}

// Close notification popup
function closeNotificationPopup() {
    document.getElementById('notificationPopup').classList.add('hidden');
}

// Handle notification click
async function handleNotificationClick(notificationId, complaintId) {
    // Mark as read
    try {
        await fetch(`/api/admin/mark_notification_read/${notificationId}`, {
            method: 'POST'
        });
        
        // Open review modal for the complaint
        openReviewModal(complaintId);
        closeNotificationPopup();
    } catch (error) {
        console.error('Error handling notification:', error);
    }
}

// Mark all notifications as read
async function markAllNotificationsRead() {
    try {
        const response = await fetch('/api/admin/notifications');
        const data = await response.json();
        
        for (const notif of data.notifications) {
            await fetch(`/api/admin/mark_notification_read/${notif.id}`, {
                method: 'POST'
            });
        }
        
        closeNotificationPopup();
        alert('✓ All notifications marked as read');
    } catch (error) {
        console.error('Error marking notifications as read:', error);
    }
}

// Filter complaints
function filterComplaints(filter) {
    currentFilter = filter;
    
    // Update button states
    document.querySelectorAll('.btn-filter').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');
    
    // Apply filter
    let filteredComplaints = allComplaints;
    
    if (filter === 'needs_review') {
        filteredComplaints = allComplaints.filter(c => c.needs_review === 1 && !c.reviewed_by);
    } else if (filter === 'reviewed') {
        filteredComplaints = allComplaints.filter(c => c.reviewed_by);
    }
    
    displayComplaints(filteredComplaints);
}

// Close modal when clicking outside
window.onclick = function(event) {
    const modal = document.getElementById('reviewModal');
    if (event.target === modal) {
        closeReviewModal();
    }
}
