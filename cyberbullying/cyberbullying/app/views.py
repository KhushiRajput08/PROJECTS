from django.shortcuts import render, redirect
from app.models import *
from django.contrib import messages
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.utils.timezone import now, timedelta
from django.db.models import Count
import pickle
from django.contrib.auth.hashers import make_password, check_password # Import for hashing



def Index(request):
    posts = Post.objects.filter(is_accepted=True)\
                        .select_related('author_id')\
                        .order_by('-date')

    return render(request, 'index.html', {'posts': posts})


def About(request):
    return render(request, 'about.html')


def SignUp(request):
    if request.method == "POST":
        # 1. Retrieve all data from the two-column HTML form
        username = request.POST.get("username")
        first_name = request.POST.get("fname")  # Matches model field
        last_name = request.POST.get("lname")  # Matches model field
        email = request.POST.get("email")
        birthdate = request.POST.get("date")  # HTML field 'date' maps to model 'birthdate'
        country = request.POST.get("country")
        state = request.POST.get("state")
        city = request.POST.get("city")
        mobile_no = request.POST.get("mobile_no")
        pass1 = request.POST.get("pass1")
        pass2 = request.POST.get("pass2")

        # --- VALIDATION CHECKS ---

        # 2. Check if user with email is already banned
        # Checking by email is sufficient, as email is unique.
        if User.objects.filter(email=email, is_banned=True).exists():
            messages.error(request, "You are banned from registering with this email address.")
            return redirect('signup')

        # 3. Check if username is already taken
        if User.objects.filter(username=username).exists():
            messages.warning(request, 'Username is already taken. Please choose another.')
            return redirect('signup')

        # 4. Check if email is already registered (not banned)
        if User.objects.filter(email=email).exists():
            messages.warning(request, 'An account with this email already exists.')
            return redirect('signup')

        # 5. Check if passwords match
        if pass1 != pass2:
            messages.error(request, "The passwords you entered did not match.")
            return redirect('signup')

        hashed_password = make_password(pass1)

        try:
            user = User(
                username=username,
                first_name=first_name,
                last_name=last_name,
                email=email,
                birthdate=birthdate,
                country=country,
                state=state,
                city=city,
                mobile_no=mobile_no,
                pass1=hashed_password,  # Storing the HASHED password
            )
            user.save()

            messages.success(request, "Registration successful! Please sign in to continue.")
            return redirect('login')

        except Exception as e:
            messages.error(request, f"An error occurred during registration: {e}")
            return redirect('signup')

    # Use the correct template name from your HTML file
    return render(request, "registration.html")


def logout(request):
    request.session.flush()  # This clears all session data and logs the user out
    messages.success(request, "Successfully logged out!")
    return redirect('index')


def Login(request):
    if request.method == "POST":
        text_input = request.POST.get("input_text")
        password = request.POST.get("password")

        try:
            # Check if user exists by email or username
            user = None
            if User.objects.filter(email=text_input).exists():
                user = User.objects.get(email=text_input)
            elif User.objects.filter(username=text_input).exists():
                user = User.objects.get(username=text_input)
            else:
                messages.error(request, "Invalid credentials.")
                return redirect('login')

            # Check if banned
            if user.is_banned:
                messages.error(request, "Your account is banned. You cannot log in.")
                return redirect('login')

            # Verify password
            if check_password(password, user.pass1):
                request.session['UserID'] = user.id
                messages.success(request, "Login successful.")
                return redirect('userhome')
            else:
                messages.error(request, "Invalid credentials.")
                return redirect('login')

        except Exception as e:
            messages.error(request, f"An error occurred during login: {e}")
            return redirect('login')

    return render(request, "login.html")



def Predict(request):
    return render(request, 'Prediction.html')






def userhome(request):
    if 'UserID' not in request.session:
        return redirect('login')

    user_id = request.session['UserID']
    logged_in_user = get_object_or_404(User, id=user_id)

    # ✅ Only accepted posts
    posts = Post.objects.filter(is_accepted=True)\
                        .select_related('author_id')\
                        .order_by('-date')

    post_data = []
    for post in posts:
        post_data.append({
            'post': post,
            'user': post.author_id,
        })

    context = {
        'data': post_data,
        'logged_in_user': logged_in_user,
    }

    return render(request, 'userhome.html', context)


def user_pending_post(request):
    if 'UserID' not in request.session:
        return redirect('login')

    user_id = request.session['UserID']
    logged_in_user = get_object_or_404(User, id=user_id)

    # ✅ Only THIS user's pending posts
    posts = Post.objects.filter(
        author_id=logged_in_user,
        is_accepted=False
    ).select_related('author_id').order_by('-date')

    post_data = []
    for post in posts:
        post_data.append({
            'post': post,
            'user': post.author_id,
        })

    return render(request, 'user_pending_post.html', {
        'data': post_data,
        'logged_in_user': logged_in_user
    })


def ban_user(request,user_id):
    user = User.objects.get(id=user_id)

    user.is_banned = True
    user.save()
    return redirect(view_user)

def unban_user(request,user_id):
    user = User.objects.get(id=user_id)

    user.is_banned = False
    user.save()
    return redirect(view_user)


def submit_review(request,post_id):
    if 'UserID' not in request.session:
        return redirect('login')

    user_id = request.session['UserID']
    user = User.objects.get(id=user_id)

    if user.is_banned:
        messages.error(request, "Your account has been banned due to spam Comments.")
        return redirect('post-detail', id=post_id)

    if request.method == "POST":
        comment = request.POST.get("comment")

        # Create a new review
        PostComment.objects.create(post_id=post_id, user_id=user_id, message=comment)

        messages.success(request, "Comment Submitted.")
        return redirect('post-detail', id=post_id)

    messages.error(request, "Unable To Submit The Comment.")
    return redirect('post-detail', id=post_id)


def rate_review(request, review_id):
    if 'UserID' not in request.session:
        return redirect('login')

    user_id = request.session['UserID']
    review = PostComment.objects.get(id=review_id)
    product = review.prod_id
    review_n_id = review_id

    # Check if the user is trying to rate their own review
    if str(review.user_id) == str(user_id):
        messages.error(request, "You cannot rate your own review.")
        return redirect('product-detail', id=review.prod_id)  # Pass product ID here

    if request.method == "POST":
        rating_value = int(request.POST.get("rating"))

        if rating_value < 1 or rating_value > 5:
            messages.error(request, "Invalid rating value.")
            return redirect('product-detail', id=review.prod_id)  # Pass product ID here

        # Update or create rating entry
        review_rating, created = ReviewRating.objects.update_or_create(
            review=review, prod_id=product, review_n_id=review_id, user_id=user_id, defaults={"rating": rating_value}
        )

        messages.success(request, "Rating Submitted Successfully")
        return redirect('product-detail', id=review.prod_id)  # Pass product ID here

    return redirect('product-detail', id=review.prod_id)  # Pass product ID here


def PostDetail(request, id):
    # Get the post
    post = Post.objects.filter(id=id).first()

    # Get all comments for that post
    comments = PostComment.objects.filter(post_id=id)

    # Create a list with comment + username
    comments_data = []
    for c in comments:
        try:
            user = User.objects.get(id=c.user_id)
            username = user.username
        except User.DoesNotExist:
            username = "Unknown User"

        comments_data.append({
            'message': c.message,
            'date': c.date,
            'username': username,
        })

    context = {
        'p': post,
        'comments': comments_data,
    }
    return render(request, 'post_detail.html', context)





import pickle
import os
import numpy as np
import joblib

# Load model & vectorizer
model_path = 'model_new/cyberbullying_model.pkl'
vectorizer_path ='model_new/tfidf_vectorizer.pkl'

# ✅ Correct loading
model = joblib.load(model_path)
vectorizer = joblib.load(vectorizer_path)

import re
import string
from nltk.corpus import stopwords

def clean_text(text):
    text = text.lower()
    text = re.sub(r'\W', ' ', text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = text.split()
    words = [w for w in words if w not in stopwords.words('english')]
    return " ".join(words)

def predict_cyberbullying(text):
    cleaned = clean_text(text)
    vector = vectorizer.transform([cleaned])

    prediction = model.predict(vector)[0]
    probability = model.predict_proba(vector)[0]

    confidence = np.max(probability) * 100

    if prediction == 1:
        return "Cyberbullying", round(confidence, 2)
    else:
        return "Neutral", round(confidence, 2)


def CreatePost(request):
    if request.method == "POST":

        # 1. Check login
        if 'UserID' not in request.session:
            messages.error(request, "You must be logged in.")
            return redirect('login')

        user_id = request.session.get('UserID')
        user = User.objects.get(id=user_id)

        # 2. Get data
        content = request.POST.get("review")
        image = request.FILES.get("image")

        try:
            # 🔥 3. Predict Cyberbullying
            result, confidence = predict_cyberbullying(content)

            # 🔥 4. Set status based on prediction
            if result == "Cyberbullying":
                status = False   # goes to pending
            else:
                status = True    # directly accepted

            # 🔥 5. Save Post
            post = Post(
                author_id=user,
                content=content,
                image_path=image if image else None,
                classification_text=result,
                is_accepted=status,
                date=timezone.now()
            )
            post.save()

            # 🔥 6. Message to user
            if status:
                messages.success(request, "Post uploaded successfully!")
            else:
                messages.warning(request, f"Post is under review (Cyberbullying detected - {confidence}%)")

            return redirect('userhome')

        except Exception as e:
            messages.error(request, f"Error: {e}")
            return redirect('create-post')

    return render(request, "create_post.html")


from django.db import transaction
@transaction.atomic
def admin_SignUp(request):
    if request.method == 'POST':
        Username = request.POST['Username']
        fname = request.POST['fname']
        lname = request.POST['lname']
        email = request.POST['email']
        mobile_no = request.POST['mobile_no']
        pass1 = request.POST['pass1']
        pass2 = request.POST['pass2']

        if AdminData.objects.filter(Username=Username).exists():
            messages.warning(request, 'Username is already exists')
            return redirect('admin_signup')

        if pass1 != pass2:
            messages.warning(request, 'Both passwords do not matched')
            return redirect('admin_signup')

        else:
            AdminData(Username=Username,
                  first_name=fname,
                  last_name=lname,
                  email=email,
                  mobile_no=mobile_no,
                  pass1=pass1
                  ).save()
            messages.success(request, 'Admin ' + request.POST['Username'] + " is saved successfully..!")
            return redirect('admin_login')
    else:
        return render(request, 'admin_registrations.html')


def admin_logout(request):
    messages.success(request, "successfully logout..!")
    return redirect('index')


def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('pass1')

        try:
            user = AdminData.objects.get(Username=username, pass1=password)
            request.session['Username'] = user.Username
            request.session['UserID'] = user.id
            messages.success(request, "Successfully logged in")
            return redirect('admin_home')
        except AdminData.DoesNotExist:
            messages.error(request, "Invalid Username or Password")
            return redirect('admin_login')

    return render(request, 'admin_login.html')


def admin_home(request):
    import io
    import base64
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas





    # find total products and users
    posts = Post.objects.filter(is_accepted=True)
    total_posts = posts.count()

    total_users = User.objects.count()

    total_comments = PostComment.objects.count()

    total_cyberbullying_detected = Post.objects.filter(is_accepted=False).count()

    # Pass both images to the frontend
    return render(request, 'admin_home.html',
                  {'total_posts':total_posts, 'total_users':total_users , 'total_reviews':total_comments,
                   'total_cyberbullying_detected': total_cyberbullying_detected })


def view_user(request):
    form = User.objects.all()
    return render(request, 'view_user.html', {'forms': form})


def view_review(request):
    form = ReviewRating.objects.all()
    return render(request, 'view_review.html', {'forms': form})


def review_list(request):
    reviews = PostComment.objects.all()

    review_data = []

    for review in reviews:
        # Get comment user
        user = User.objects.filter(id=review.user_id).first()

        # Get post
        post = Post.objects.filter(id=review.post_id).first()

        # Get post author
        post_author = post.author_id if post else None

        review_data.append({
            'comment_id': review.id,  # ✅ Added this
            'comment_by': user.username if user else "Unknown User",
            'post_id': review.post_id,
            'posted_by': post_author.username if post_author else "Unknown Author",
            'comment': review.message,
            'comment_date': review.date
        })

    return render(request, 'view_review.html', {'review_data': review_data})

def delete_user(request, user_id):
    user = User.objects.filter(id=user_id).first()
    if user:
        PostComment.objects.filter(user_id=user.id).delete()
        ReviewRating.objects.filter(user_id=user.id).delete()

        user.delete()
        messages.success(request, "User Deleted Successfully")
        return redirect('view_user')  # Redirect to a list of reviews or another page



def post_list(request):
    posts = Post.objects.filter(is_accepted=True).order_by('-date')

    post_data = []

    for post in posts:
        post_data.append({
            'post_id': post.id,
            'posted_by': post.author_id.username if post.author_id else "Unknown",
            'content': post.content,
            'image': post.image_path.url if post.image_path else None,
            'date': post.date,
        })

    return render(request, 'view_post.html', {'post_data': post_data})

def delete_post_admin(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    post.delete()

    messages.success(request, "Post deleted successfully.")
    return redirect('post_list')


def delete_comment(request, comment_id):
    comment = get_object_or_404(PostComment, id=comment_id)

    comment.delete()
    messages.success(request, "Comment deleted successfully.")

    return redirect('review_list')



def view_cyberbullying_post(request):
    posts = Post.objects.filter(is_accepted=False)\
                        .select_related('author_id')\
                        .order_by('-date')

    return render(request, 'cyberbullying_posts.html', {'posts': posts})

from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages

def accept_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    post.is_accepted = True
    post.save()

    messages.success(request, "Post approved successfully.")
    return redirect('view_cyberbullying_post')

def reject_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    # Save into rejected table
    RejectedPost.objects.create(
        original_post_id=post.id,
        author=post.author_id,
        content=post.content,
        image_path=post.image_path,
        classification_text=post.classification_text,
        rejected_reason="Cyberbullying content"
    )

    # Delete from main table
    post.delete()

    messages.error(request, "Post rejected and stored.")
    return redirect('view_cyberbullying_post')

def view_rejected_posts(request):

    rejected_posts = RejectedPost.objects.all().select_related('author').order_by('-rejected_at')

    return render(request, 'rejected_posts.html', {
        'rejected_posts': rejected_posts
    })


def restore_post(request, rejected_id):
    rejected = get_object_or_404(RejectedPost, id=rejected_id)

    Post.objects.create(
        id=rejected.original_post_id,
        author_id=rejected.author,
        content=rejected.content,
        image_path=rejected.image_path,
        classification_text="restored",
        is_accepted=True
    )

    rejected.delete()
    return redirect('view_rejected_posts')

def delete_rejected_post(request, rejected_id):
    post = get_object_or_404(RejectedPost, id=rejected_id)
    post.delete()
    return redirect('view_rejected_posts')
# ===================================================
#                 User Profile
# ===================================================

def user_profile(request):
    if 'UserID' not in request.session:
        messages.error(request, "Please log in to access your profile.")
        return redirect('login')

    user_id = request.session['UserID']
    logged_in_user = get_object_or_404(User, id=user_id)

    user_posts = Post.objects.filter(author_id=logged_in_user).order_by('-date')

    context = {
        'logged_in_user': logged_in_user,
        'user_posts': user_posts
    }
    return render(request, 'user_profile.html', context)


def delete_post(request, post_id):
    if 'UserID' not in request.session:
        messages.error(request, "You must be logged in to perform this action.")
        return redirect('login')

    post = get_object_or_404(Post, id=post_id)

    if post.author_id.id != request.session['UserID']:
        messages.error(request, "You can only delete your own posts.")
        return redirect('user_profile')

    post.delete()
    messages.success(request, "Your post has been deleted successfully.")
    return redirect('user_profile')


def update_password(request):
    if request.method == "POST" and 'UserID' in request.session:
        user = User.objects.get(id=request.session['UserID'])
        old_password = request.POST.get("old_password")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        if not check_password(old_password, user.pass1):
            messages.error(request, "Current password is incorrect.")
            return redirect('user_profile')

        if new_password != confirm_password:
            messages.error(request, "New passwords do not match.")
            return redirect('user_profile')

        user.pass1 = make_password(new_password)
        user.save()
        messages.success(request, "Password updated successfully.")
        return redirect('user_profile')

    messages.error(request, "Invalid request.")
    return redirect('user_profile')


# ================================================
#                  forget Password
# ================================================

def forget_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')

        # set session to indentify from which function we are getting call to verify otp function
        request.session['request_otp_source'] = "forget_password"
        request.session['email_for_forget_password'] = email

        # Send OTP email
        subject = "Your OTP for Forget Password"
        message = (
            "Cyberbullying Detection \n"
            "OTP is valid for 10 minutes only. \n"
        )

        if not email:
            messages.error(request, "Email is required")
            return redirect('forget_password')

        check_user_email_exist = User.objects.filter(email=email).exists()
        if check_user_email_exist:
            send_otp(request, email, subject, message)
            messages.success(request, f"OTP sent successfully to {email}")
            return redirect('verify_otp')
        else:
            messages.error(request, "Email is not registered")
            return redirect('forget_password')

    return render(request,"forget_password.html")

from django.contrib.auth.hashers import make_password
from django.contrib import messages
from django.shortcuts import redirect, render, get_object_or_404

def request_for_update_password(request):
    if request.method == "POST":
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        if new_password != confirm_password:
            messages.error(request, "New passwords do not match.")
            return redirect('user_profile')

        email_for_forget_password = request.session.get('email_for_forget_password')
        if not email_for_forget_password:
            messages.error(request, "Session expired. Please try again.")
            return redirect('forget_password')

        # Use get() to retrieve a single user object
        user = get_object_or_404(User, email=email_for_forget_password)

        user.pass1 = make_password(new_password)
        user.save()

        # Cleanup session
        del request.session['email_for_forget_password']

        messages.success(request, "Password updated successfully.")
        return redirect('login')

    return render(request, 'update_password_request.html')


#=========================================================
#                   Login with OTP
#=========================================================

from django.core.mail import send_mail
from django.conf import settings
import random
import time


# Store OTP and time per email
otp_storage = {}  # { email: {"otp": 123456, "time": 1234567890.0} }


def send_otp(request, email, subject, message):
    otp = random.randint(100000, 999999)  # Generate 6-digit OTP

    otp_storage[email] = {
        "otp": otp,
        "time": time.time()
    }

    # Save email in session so we can use it later
    request.session['otp_email'] = email

    from_email = settings.EMAIL_HOST_USER
    recipient_list = [email]

    final_message = (
        f"Cyberbullying Detection System\n\n"
        f"Your OTP is: {otp}\n"
        f"This OTP is valid for 10 minutes.\n"
        f"Do not share this OTP with anyone."
    )

    html_message = f"""
    <!DOCTYPE html>
    <html>
    <body style="margin:0;padding:0;background:#f4f6f9;font-family:Arial,sans-serif;">
        <table width="100%" cellpadding="0" cellspacing="0" style="padding:30px 0;">
            <tr>
                <td align="center">

                    <table width="600" cellpadding="0" cellspacing="0"
                           style="background:#ffffff;border-radius:10px;overflow:hidden;">

                        <tr>
                            <td align="center"
                                style="background:#2563eb;padding:25px;color:white;">
                                <h1 style="margin:0;">Cyberbullying Detection</h1>
                                <p style="margin:5px 0 0 0;">Login Verification</p>
                            </td>
                        </tr>

                        <tr>
                            <td style="padding:35px;color:#333;">

                                <h2>Hello User,</h2>

                                <p>
                                    We received a request to log in to your account.
                                    Please use the OTP below to continue.
                                </p>

                                <div style="
                                    background:#eff6ff;
                                    border:2px dashed #2563eb;
                                    border-radius:8px;
                                    padding:20px;
                                    text-align:center;
                                    margin:30px 0;
                                ">
                                    <p style="margin:0;">Your One-Time Password</p>

                                    <h1 style="
                                        margin:10px 0 0 0;
                                        color:#2563eb;
                                        letter-spacing:8px;
                                        font-size:36px;
                                    ">
                                        {otp}
                                    </h1>
                                </div>

                                <p><strong>OTP Validity:</strong> 10 Minutes</p>

                                <p>
                                    Never share this OTP with anyone. Our team will
                                    never ask for your OTP.
                                </p>

                                <p>
                                    If you did not request this login, simply ignore
                                    this email.
                                </p>

                            </td>
                        </tr>

                        <tr>
                            <td align="center"
                                style="background:#f8fafc;padding:15px;color:#777;">
                                © 2026 Cyberbullying Detection System
                            </td>
                        </tr>

                    </table>

                </td>
            </tr>
        </table>
    </body>
    </html>
    """

    send_mail(
        subject,
        final_message,
        from_email,
        recipient_list,
        html_message=html_message
    )

def otp_login_home(request):
    if request.method == 'POST':
        email = request.POST.get('email')

        # set session to indentify from which function we are getting call to verify otp function
        request.session['request_otp_source'] = "otp_login_home"

        # Send OTP email
        subject = "Your OTP for Login"

        message = (
            "Cyberbullying Detection \n"
            "OTP is valid for 10 minutes only. \n"
        )

        if not email:
            messages.error(request, "Email is required")
            return redirect('otp_login')

        check_user_email_exist = User.objects.filter(email=email).exists()
        if check_user_email_exist:
            send_otp(request, email, subject, message)
            messages.success(request, f"OTP sent successfully to {email}")
            return redirect('verify_otp')
        else:
            messages.error(request, "Email is not registered")
            return redirect('otp_login')

    return render(request, 'OTP/otp_login_home.html')

def verify_otp(request):
    if request.method == "POST":
        otp = request.POST.get("otp")


        email = request.session.get("otp_email")
        current_time = time.time()

        request_from_page = request.session['request_otp_source']
        del request.session['request_otp_source']

        print(otp_storage)

        if not otp:
            messages.error(request, "OTP is required")
            return redirect('verify_otp')

        if not email or email not in otp_storage:
            messages.error(request, "No OTP found. Please request again.")
            return redirect('otp_login_home')

        stored_otp = otp_storage[email]["otp"]
        otp_time = otp_storage[email]["time"]

        # Check if OTP expired (10 minutes)
        if current_time - otp_time > 600:
            del otp_storage[email]
            messages.error(request, "OTP has expired. Please request a new one.")
            return redirect('otp_login_home')

        # Check if OTP matches
        if int(otp) == stored_otp:
            user = User.objects.filter(email=email).first()
            request.session['user_id'] = user.id

            # Cleanup after success
            del otp_storage[email]
            del request.session['otp_email']

            if request_from_page == "otp_login_home":
                messages.success(request, "Logged in Successfully")
                request.session['UserID'] = user.id
                return redirect('userhome')
            elif request_from_page == "forget_password":
                messages.success(request, "OTP Verified Successfully")
                return redirect('request_for_update_password')
            else:
                messages.success(request, "Unable to find suitable request")
                return redirect("/")

        messages.error(request, "Invalid OTP")
        return redirect('verify_otp')

    return render(request, 'OTP/verify_otp.html')

def resend_otp(request):
    email = request.session.get("otp_email")

    if not email:
        messages.error(request, "No email found. Please login again.")
        return redirect('otp_login')

    # Generate and send new OTP
    otp = random.randint(100000, 999999)
    otp_storage[email] = {
        "otp": otp,
        "time": time.time()
    }

    subject = "Cyberbullying OTP (Resent)"
    message = (
        f"Your new OTP is {otp}. Please use this to log in. \n"
        f"OTP is valid for 10 minutes only."
    )
    from_email = settings.EMAIL_HOST_USER
    recipient_list = [email]

    send_mail(subject, message, from_email, recipient_list)

    messages.success(request, f"New OTP has been sent to {email}")
    return redirect('verify_otp')
