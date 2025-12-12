from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
import qrcode.constants
from Admin.models import Intelligent
from django.http import HttpResponseRedirect
from django.contrib import messages
from django.contrib.auth import logout
from .models import Course
from .forms import CourseForm
from django.forms import modelformset_factory
from django.contrib.auth.hashers import check_password, make_password
from django.contrib import messages
from django.shortcuts import render, redirect
from Admin.models import *
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler
from urllib.parse import urlencode
from django.contrib.auth.decorators import login_required
from .forms import PaymentForm
from django.http import HttpResponseBadRequest
import logging
from django.db.models import Q

# str(student_instance.name)
# + expression
# + str(course.cname)
# + expression
# + "UPI"
# + expression
# + "Pending"+expression+str(datetime.now())+str(course.cost)
from django.http import JsonResponse

def updateString(request):
    try:
        id=request.GET.get('id','')
        action=request.GET.get('action','')
        data = contract_point.functions.getString().call({"from": "0x4a0B5D2Bf715468a8C863E0C7C65864C530cd1e0"})
        setString=""
        for i in range(len(data)):
            if id == str(i):
                view=str(data[i]).split(expression)
                view[3]=action
                view[0]=str(view[0]).replace("('",'')
                for p in view:
                    setString+=p+expression
                
        contract_point.functions.upDate(
            setString,int(id)
        ).transact({
            'from':"0x4a0B5D2Bf715468a8C863E0C7C65864C530cd1e0"
        })
        return JsonResponse({'type':'Success'})
    except Exception as e:
        return JsonResponse({'type',str(e)})

def paymentsView(request):
    data = contract_point.functions.getString().call(
        {"from": "0x4a0B5D2Bf715468a8C863E0C7C65864C530cd1e0"}
    )
    result = []
    
    for i in range(len(data)):
        tt = str(data[i]).split(expression)
        user=Intelligent.objects.filter(email=request.session["useremail"]).last()
        print(len(tt))
        if len(tt)==9:
            if user.name==tt[0].replace("('", ""):
                result.append({
                        "type": "Card",
                        "user": tt[0].replace("('", ""),
                        "course": tt[1],
                        "payment_method": tt[2],
                        "card_number": tt[3],
                        "cvv": tt[4],
                        "card_expiry": tt[5],
                        "status": tt[6],
                        "date": tt[7],
                        "cost": str(tt[8]).split("',")[0],
                    }
                )
        else:
            name=tt[0].replace('("', "")
            name=name.replace("('",'')
            if user.name == name:    
                result.append({
                    "type": "UPI",
                    "user": name,
                    "course": tt[1],
                    "status": tt[3],
                    "date": tt[4],
                    "cost": str(tt[5]).split("',")[0],
                }
            )
    return render(request, "user_payments.html", {"result": result})


# Create your views here.
# index
def index(request):
    return render(request, "indexg.html")


def admin_login(request):
    return render(request, "admin_login.html")


def view_tutors_list(request):
    data = Intelligent.objects.filter(actor="tutor").values(
        "id",
        "name",
        "email",
        "number",
        "password",
        "actor",
        "qualification",
        "subject",
        "address",
        "experience",
    )
    return render(request, "view_tutor_list.html", {"results": list(data)})


def sendRequest(request):
    if request.method == "POST":
        name = request.POST.get("name", "")
        subject = request.POST.get("subject", "")
        id = request.POST.get("id", "")
        number = request.POST.get("number", "")
        taddress = request.POST.get("taddress", "")
        uemail = request.session["useremail"]
        user = Intelligent.objects.filter(email=uemail).last()
        Requests(
            tutorID=id,
            tname=name,
            tsubject=subject,
            tid=id,
            taddress=taddress,
            uid=user.id,
            uname=user.name,
            tmobile=number,
            uemail=user.email,
            umobile=user.number,
            status="Pending to Accept",
        ).save()

    return redirect("requestsPoint")


def requestsPoint(request):
    uemail = request.session["useremail"]
    data = Requests.objects.filter(uemail=uemail).values(
        "tutorID",
        "id",
        "tname",
        "tsubject",
        "tid",
        "uid",
        "uname",
        "uemail",
        "umobile",
        "tmobile",
        "status",
        "taddress",
    )
    return render(request, "requests.html", context={"data": list(data)})


def tutor_view(request):
    # Get search query from GET parameters
    search_query = request.GET.get("q", "")

    # Filter tutors (actor='tutor') and apply search query on address
    tutors = Intelligent.objects.filter(actor="tutor")
    if search_query:
        tutors = tutors.filter(
            Q(address__icontains=search_query)
            | Q(subject__icontains=search_query)
            | Q(name__icontains=search_query)
        )

    context = {
        "tutors": tutors,
        "search_query": search_query,
    }
    return render(request, "tutor_view.html", context)


# about
def about(request):
    return render(request, "about.html")


def tutor(request):
    return render(request, "u_tutor.html")


# register
def register(request):
    view_type = "u_register.html"
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        number = request.POST.get("number")
        password = request.POST.get("password")
        c_password = request.POST.get("c_password")
        type = request.POST.get("type")
        address = request.POST.get("address")
        if type == "tutor":
            view_type = "u_tutor.html"

        print(name, email, number, password, c_password)

        if password == c_password:
            if Intelligent.objects.filter(email=email).exists():
                messages.error(request, "This email is already registered.")
                return render(request, view_type)
            if type != "tutor":
                intelligent = Intelligent(
                    name=name, email=email, number=number, password=password, actor=type
                )
            else:
                qualifications = request.POST.get("qualifications", "")
                subjects = request.POST.get("subjects", "")
                experience = request.POST.get("experience", "")
                intelligent = Intelligent(
                    name=name,
                    email=email,
                    number=number,
                    password=password,
                    actor=type,
                    qualification=qualifications,
                    subject=subjects,
                    address=address,
                    experience=experience,
                )
            intelligent.save()

            # Intelligent profile will be created automatically via the signal
            messages.success(request, "Registration successful! Please log in.")
            return render(request, view_type, {"login": "dfjkdfjk"})
        else:
            messages.error(request, "Passwords do not match!")
            return render(request, view_type)
    return render(request, view_type)


def statusUpdate(request):
    if request.method == "POST":
        id = request.POST.get("id", 0)
        Requests.objects.filter(id=int(id)).update(status="Accepted By Tutor")
        return redirect("pendingRequest")


def acceptedTutor(request):
    tutorId = request.session["tutorId"]
    data = Requests.objects.filter(tutorID=tutorId, status="Accepted By Tutor").values(
        "tutorID",
        "id",
        "tname",
        "tsubject",
        "tid",
        "uid",
        "uname",
        "uemail",
        "umobile",
        "status",
        "taddress",
    )
    return render(request, "tutor/accepted.html", context={"data": list(data)})


# login
def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        type = request.POST.get("type")
        view_type = "u_register.html"
        if type == "tutor":
            view_type = "u_tutor.html"
        elif type == "admin":
            view_type = "admin.html"

        if type == "admin":
            if email == "admin@gmail.com" and password == "admin":
                return render(request, view_type)

        user = Intelligent.objects.filter(email=email).first()
        if user:
            if user.password == password and user.actor == type:
                request.session["useremail"] = email
                if user.actor == "tutor":
                    view_type = "tutor/index.html"
                    request.session["tutorId"] = user.id
                    return redirect("pendingRequest")

                elif user.actor == "student":
                    view_type = "courses.html"
                    return render(request, view_type)
            else:
                messages.error(request, "Password is incorrect.")
                return render(request, view_type)
        else:
            messages.error(request, "User with this email does not exist.")
            return render(request, view_type)
    return render(request, "login.html")


def pendingRequest(request):
    tutorId = request.session["tutorId"]
    data = Requests.objects.filter(tutorID=tutorId, status="Pending to Accept").values(
        "tutorID",
        "id",
        "tname",
        "tsubject",
        "tid",
        "uid",
        "uname",
        "uemail",
        "umobile",
        "status",
        "taddress",
    )
    return render(request, "tutor/index.html", context={"data": list(data)})


# logout
def custom_logout(request):
    logout(request)
    return render(request, "indexg.html")


# change Password
def change_password(request):
    if request.method == "POST":
        email = request.POST.get("email")
        current_password = request.POST.get("current_password")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        user = Intelligent.objects.get(email=email)

        if new_password != confirm_password:
            messages.error(request, "New passwords do not match.")
            return render(request, "change_password.html")

        try:
            user = Intelligent.objects.get(email=email)

            if user.password == current_password:
                user.password = new_password
                user.save()
            else:
                messages.error(request, "your current Password is inncorrect")
                return render(request, "change_password.html")
        except:
            messages.error(request, "Email address does not exist.")
            return render(request, "change_password.html")
        messages.success(request, "Your password has been updated successfully.")
        return redirect("login")

    return render(request, "change_password.html")


# admin module
# admin Home
def admin(request):

    return render(request, "admin.html")


# admin add Courses
def add_course(request):
    if request.method == "POST":
        cname = request.POST.get("cname")
        cid = request.POST.get("cid")
        cost = request.POST.get("cost")
        duration = request.POST.get("duration")
        address = request.POST.get("adress")
        startDate = request.POST.get("startDate")
        endDate = request.POST.get("endDate")
        print(cname, cid, cost, duration, startDate, endDate)
        query1 = Course(
            cname=cname,
            address=address,
            cid=cid,
            cost=cost,
            duration=duration,
            startDate=startDate,
            endDate=endDate,
        )
        query1.save()
    return render(request, "add_course.html")


# admin View Courses
def view_course(request):
    courses = Course.objects.all()
    return render(request, "view_course.html", {"courses": courses})


# admin update course
def update_course(request, cid):

    course = get_object_or_404(Course, cid=cid)
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, "Course updated successfully.")
            return redirect("view_course")
    else:
        form = CourseForm(instance=course)
    return render(request, "update_course.html", {"form": form, "course": course})


# admin update course
def delete_course(request, id):
    d = Course.objects.get(id=id)
    d.delete()
    return redirect("view_course")


# admin Add Quiz
def add_quiz(request):
    if request.method == "POST":
        quiz_name = request.POST.get("quiz_name")

        # Create a Category instance
        quiz = Category.objects.create(category_name=quiz_name)  # Fixed attribute name

        question_count = 1
        while f"question_text_{question_count}" in request.POST:
            question_text = request.POST.get(f"question_text_{question_count}")

            # Create a Question1 instance associated with the created quiz
            question = Question1.objects.create(category=quiz, question=question_text)

            # Loop through options (1 to 4)
            for option_num in range(1, 5):
                option_text = request.POST.get(
                    f"option_text_{question_count}_{option_num}"
                )
                is_correct = request.POST.get(
                    f"correct_option_{question_count}"
                ) == str(option_num)

                if option_text:
                    # Create an Answer instance for each option
                    Answer.objects.create(
                        question=question,
                        answer=option_text,  # Ensure the field name matches the model
                        is_correct=is_correct,
                    )

            question_count += 1

        return redirect("add_quiz")  # Redirect after form submission to clear form data

    return render(request, "add_quiz.html")


# admin view student quiz results
def view_results(request):

    results = QuizResult.objects.all()

    return render(
        request,
        "view_results.html",
        {
            "results": results,
        },
    )


# student module
# student home
def home(request):
    useremail = request.session["useremail"]
    return render(request, "home.html")


# course Recommendation
def recommend(request):
    if request.method == "POST":
        gender = request.POST.get("gender")
        average = request.POST.get("average")
        attempts = request.POST.get("attempts")
        rating = request.POST.get("rating")
        print(gender, average, attempts, rating)

        file_path = r"Admin/Dataset/CourseRecommendationdata.csv"
        df = pd.read_csv(file_path)

        # Preprocessing
        df["AverageScore"] = df[
            [
                "AssignmentOneCurrentScore",
                "AssignmentTwoCurrentScore",
                "AssignmentThreeCurrentScore",
            ]
        ].mean(axis=1)
        df["TotalAttempts"] = df[
            ["AssignmentOneAttempt", "AssignmentTwoAttempt", "AssignmentThreeAttempt"]
        ].sum(axis=1)
        df.drop(
            columns=[
                "AssignmentOneAttempt",
                "AssignmentTwoAttempt",
                "AssignmentThreeAttempt",
                "Student ID",
                "AssignmentOneCurrentScore",
                "AssignmentTwoCurrentScore",
                "AssignmentThreeCurrentScore",
            ],
            inplace=True,
        )

        # TF-IDF Vectorization
        tfidf_vectorizer = TfidfVectorizer(stop_words="english")
        tfidf_matrix = tfidf_vectorizer.fit_transform(df["Course"])

        # Scaling numerical features
        scaler = StandardScaler()
        scaled_features = scaler.fit_transform(
            df[["Gender", "Rating", "AverageScore", "TotalAttempts"]]
        )

        # Combine numerical and TF-IDF features
        combined_features = np.hstack((scaled_features, tfidf_matrix.toarray()))

        # Fit KNN model
        knn = NearestNeighbors(n_neighbors=10, algorithm="auto").fit(combined_features)

        # New student's features
        new_student_features = np.array([gender, rating, average, attempts]).reshape(
            1, -1
        )
        new_student_features_scaled = scaler.transform(new_student_features)

        # Zero vector for TF-IDF (as we don't have a new course description)
        tfidf_zero_vector = np.zeros(tfidf_matrix.shape[1])

        # Combine new student's scaled numerical features with zero TF-IDF vector
        new_student_combined_features = np.hstack(
            (new_student_features_scaled, tfidf_zero_vector.reshape(1, -1))
        )

        # Finding nearest neighbors
        distances, indices = knn.kneighbors(new_student_combined_features)

        # Extract recommended courses
        recommended_courses = df.iloc[indices[0]]["Course"].values

        # Convert recommended courses to a list of strings and URL encode them
        recommended_courses_list = list(recommended_courses)  # Convert to list
        return render(
            request, "result.html", {"recommended_courses": recommended_courses_list}
        )
    return render(request, "recommend.html")


# recommendation result page
def result(request):
    recommended_courses = request.GET.get("recommended_courses", "").split(",")
    return render(request, "result.html", {"recommended_courses": recommended_courses})


# view quiz
def get_quiz(request):
    useremail = request.session["useremail"]
    print("useremailsession:", useremail)
    categories = Category.objects.all()  # Fetch all categories created by the admin
    selected_quiz = None
    questions_with_answers = []
    result = None

    # Handle POST request
    if request.method == "POST":

        if "quiz_id" in request.POST:

            # User has selected a quiz to view
            quiz_id = request.POST.get("quiz_id")
            selected_quiz = get_object_or_404(Category, id=quiz_id)
            questions = (
                selected_quiz.questions.all()
            )  # Access questions with the correct related name

            for question in questions:
                answers = (
                    question.question_answer.all()
                )  # Fetch answers related to the question
                questions_with_answers.append(
                    {"question": question, "answers": answers}
                )

        else:
            # User is submitting quiz answers for validation
            selected_quiz_id = request.POST.get("selected_quiz_id")

            try:
                selected_quiz = Category.objects.get(id=selected_quiz_id)
            except Category.DoesNotExist:
                return HttpResponseBadRequest("Quiz not found.")

            questions = selected_quiz.questions.all()

            correct_answers = 0
            total_questions = questions.count()

            for question in questions:
                selected_answer_id = request.POST.get(f"question_{question.id}")
                if selected_answer_id:
                    try:
                        answer = Answer.objects.get(id=selected_answer_id)
                        if answer.is_correct:
                            correct_answers += 1
                    except Answer.DoesNotExist:
                        continue
            try:
                # Fetch the Intelligent instance based on the useremail
                student_instance = Intelligent.objects.get(email=useremail)
            except Intelligent.DoesNotExist:
                return HttpResponseBadRequest(f"User with email {useremail} not found.")

            savedata = QuizResult(
                student=student_instance,
                quiz=selected_quiz,
                correct_answers=correct_answers,
                total_questions=total_questions,
            )
            savedata.save()

            result = {
                "correct": correct_answers,
                "total": total_questions,
            }

    return render(
        request,
        "get_quiz.html",
        {
            "categories": categories,
            "selected_quiz": selected_quiz,
            "questions_with_answers": questions_with_answers,
            "result": result,
        },
    )


def courses(request):
    search = request.GET.get("q", "")
    selected_cnames = request.GET.getlist("cname")  # List of selected course names
    selected_addresses = request.GET.getlist("address")  # List of selected addresses

    # Base query for courses
    if search or selected_cnames or selected_addresses:
        query = Q()
        if search:
            # General search across both fields
            query |= Q(cname__icontains=search) | Q(address__icontains=search)
        if selected_cnames:
            # Filter by selected course names
            query |= Q(cname__in=selected_cnames)
        if selected_addresses:
            # Filter by selected addresses
            query |= Q(address__in=selected_addresses)
        courses = Course.objects.filter(query)
    else:
        # No search or selections, get all courses
        courses = Course.objects.all()

    # Get distinct categories from the results
    distinct_cnames = courses.values("cname").distinct()
    distinct_addresses = courses.values("address").distinct()

    return render(
        request,
        "courses.html",
        {
            "courses": courses,
            "distinct_cnames": distinct_cnames,
            "distinct_addresses": distinct_addresses,
            "search_query": search,
            "selected_cnames": selected_cnames,
            "selected_addresses": selected_addresses,
        },
    )


# payment page for course
def upi(request, cid):
    useremail = request.session["useremail"]
    course = get_object_or_404(Course, cid=cid)

    result_message = ""

    if request.method == "POST":
        # intelligent_profile = request.user.intelligent
        try:
            # Fetch the Intelligent instance based on the useremail
            student_instance = Intelligent.objects.get(email=useremail)
        except Intelligent.DoesNotExist:
            return HttpResponseBadRequest(f"User with email {useremail} not found.")

            # user=student_instance,
            # course=course,
            # payment_method=payment_method,
            # card_number=card_number,
            # cvv=cvv,
            # card_expiry=card_expiry,
            # status="completed",

        contract_point.functions.addString(
            str(student_instance.name)
            + expression
            + str(course.cname)
            + expression
            + "UPI"
            + expression
            + "Pending"
            + expression
            + str(datetime.now())+expression
            + str(course.cost)
        ).transact({"from": "0x4a0B5D2Bf715468a8C863E0C7C65864C530cd1e0"})

        result_message = "Your Payment was Successfully Completed"
        return redirect('courses')
    return render(
        request,
        "upi.html",
        {
            "course": course,
            "result_message": result_message,
            "image": qr_generate("chmadhusri455@oksbi", "Charan", course.cost),
        },
    )


import qrcode
from io import BytesIO
from PIL import Image
import base64


def qr_generate(upiId, payyee_name, amount, currency="INR", tranaction="Payment"):
    upi_url = f"upi://pay?pa={upiId}&pn={payyee_name}&am={amount}&cu={currency}&tn={tranaction}"
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(upi_url)
    qr.make(fit=True)
    qr_image = qr.make_image(fill_color="black", back_color="white")
    buffer = BytesIO()
    qr_image.save(buffer, format="PNG")
    base64_string = base64.b64encode(buffer.getvalue()).decode("utf-8")
    return f"data:image/png;base64,{base64_string}"


# payment page for course
def payment(request, cid):
    useremail = request.session["useremail"]
    course = get_object_or_404(Course, cid=cid)

    result_message = ""

    if request.method == "POST":
        payment_method = request.POST.get("payment_method")
        card_number = request.POST.get("card_number")
        cvv = request.POST.get("cvv")
        card_expiry = request.POST.get("card_expiry")
        print(payment_method, cvv, card_number, card_expiry)

        # intelligent_profile = request.user.intelligent
        try:
            # Fetch the Intelligent instance based on the useremail
            student_instance = Intelligent.objects.get(email=useremail)
        except Intelligent.DoesNotExist:
            return HttpResponseBadRequest(f"User with email {useremail} not found.")

            # user=student_instance,
            # course=course,
            # payment_method=payment_method,
            # card_number=card_number,
            # cvv=cvv,
            # card_expiry=card_expiry,
            # status="completed",

        contract_point.functions.addString(
            str(student_instance.name)
            + expression
            + str(course.cname)
            + expression
            + str(payment_method)
            + expression
            + str(card_number)
            + expression
            + str(cvv)
            + expression
            + str(card_expiry)
            + expression
            + "completed"
            + expression
            + str(datetime.now())
            + expression
            + str(course.cost)
        ).transact({"from": "0x4a0B5D2Bf715468a8C863E0C7C65864C530cd1e0"})

        result_message = "Your Payment was Successfully Completed"
    return render(
        request, "payment.html", {"course": course, "result_message": result_message}
    )


expression = "87648723487236472364KJLDFJLKJKLDJFKLDJFKLDJFLK(*$&*($&*(#)))"


# admin view student Payment Details
def view_payment(request):
    data = contract_point.functions.getString().call(
        {"from": "0x4a0B5D2Bf715468a8C863E0C7C65864C530cd1e0"}
    )
    result = []
    for i in range(len(data)):
        tt = str(data[i]).split(expression)
        try:
            if len(tt)==9:
                result.append(
                    {
                        "type": "Card",
                        "user": tt[0].replace("('", ""),
                        "course": tt[1],
                        "payment_method": tt[2],
                        "card_number": tt[3],
                        "cvv": tt[4],
                        "card_expiry": tt[5],
                        "status": tt[6],
                        "date": tt[7],
                        "id":i,
                        "cost":str(tt[8]).split("',")[0]
                    }
                )
            else:
                result.append(
                    {
                        "type": "UPI",
                        "user": tt[0].replace('("', ""),
                        "course": tt[1],
                        "status": tt[3],
                        "date": tt[4],
                        "id":i,
                        "cost":str(tt[5]).split("',")[0]
                    }
                )
        except Exception as e:
            print(e)


    return render(request, "view_payment.html", {"result": result})


from web3 import Web3
import json
from datetime import datetime

web3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))
with open("blocks/build/contracts/Purchases.json") as L:
    contract_point = web3.eth.contract(
        abi=json.load(L)["abi"], address="0x8FAeb8f1618b245203605f78b47d4Db321Cfa5CF"
    )
