from django.urls import path
from . import views



urlpatterns = [
    path('',views.Index,name='index'),

    path('login/',views.Login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('signup/',views.SignUp, name='signup'),

    path('user_home/',views.userhome, name='userhome'),

    path('prediction/', views.Predict, name='predict'),
    path('create_post/', views.CreatePost, name='create-post'),
    path('user_pending_post/', views.user_pending_post, name='user_pending_post'),
    path('user_home/post_detail/<int:id>/',views.PostDetail, name='post-detail'),
    path('about/',views.About, name='about'),

    path('product/<int:post_id>/submit_review/', views.submit_review, name='submit_review'),
    path('rate-review/<int:review_id>/', views.rate_review, name='rate-review'),
    path('admin_login/',views.admin_login, name='admin_login'),
    path('admin_logout/', views.admin_logout, name='admin_logout'),
    path('admin_signup/',views.admin_SignUp, name='admin_signup'),
    path('admin_home/',views.admin_home, name='admin_home'),
    path('view_user/',views.view_user, name='view_user'),
    path('review_list/',views.review_list, name='review_list'),

    path('delete-comment/<int:comment_id>/', views.delete_comment, name='delete_comment'),
    path('delete-user/<int:user_id>/', views.delete_user, name='delete-user'),
    path('ban-user/<int:user_id>/', views.ban_user, name="ban-user"),
    path('unban-user/<int:user_id>/', views.unban_user, name="unban-user"),
    path('post_list/', views.post_list, name="post_list"),
    path('delete_post_by_admin/<int:post_id>/', views.delete_post_admin, name="delete_post_by_admin"),

    path('view_cyberbullying_post/', views.view_cyberbullying_post, name='view_cyberbullying_post'),
    path('accept-post/<int:post_id>/', views.accept_post, name='accept_post'),
    path('reject-post/<int:post_id>/', views.reject_post, name='reject_post'),
    path('view_rejected_posts/', views.view_rejected_posts, name='view_rejected_posts'),
    path('restore-post/<int:rejected_id>/', views.restore_post, name='restore_post'),
    path('delete-rejected-post/<int:rejected_id>/', views.delete_rejected_post, name='delete_rejected_post'),



# ---------------- User Profile Urls-------------------
    path('user_profile/', views.user_profile, name='user_profile'),
    path('delete_post/<int:post_id>/', views.delete_post, name='delete_post'),
    path('update_password/', views.update_password, name='update_password'),


    path('forget_password/', views.forget_password, name='forget_password'),
    path('request_for_update_password/', views.request_for_update_password, name='request_for_update_password'),


# ----------------------- OTP LOGIN --------------------------
    # otp login
    path('otp_login_home/', views.otp_login_home, name="otp_login_home"),
    path('otp_login_home/verify_otp/', views.verify_otp, name="verify_otp"),
    path('otp_login_home/verify_otp/resend_OTP/', views.resend_otp, name="resend_OTP"),
]
from django.conf import settings
from django.conf.urls.static import static

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
