from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

# .models ka matlab hai: isi accounts app ke models.py se import karo.
from .models import Students, Mentors

# complaints app ke Complaint model ko use kar rahe hai,
# kyunki student ke complaints database se nikalne hai.
from complaints.models import Complaint

# Forms user ka input validate karke model mein save karne mein help karte hai.
from .forms import SignupForm, LoginForm




def login(request):
    if request.method != "POST":
        form = LoginForm()
        return render(request, 'accounts/login.html', {'form': form})

    # yeh neeche wali line cleaned wale funcion se save data fetch karke form variable mein bhar deti hai
     # we have to redirect to the new function for dashbaord
        # YHN PR USER ROLE KE BASIS PR PAGES KHULENGE THIK HAI?
        # USKA CODE DAALNA HAI YHN PR THIK HAI?
        # THIK H ? CHOMU
        
    else:
        form = LoginForm(request.POST) # here we have redirected the user to the form for filling the signup form
        if form.is_valid():
            # this fetches the data from the form 
            # and this stores in database in session
            request.session['username'] = form.cleaned_data['username'] # username from the forms
            request.session['role'] = form.cleaned_data['role'] # role from the forms
    
            return redirect("dashboard")
        # returning the invalid form credentionsls
        else :
            # LOGIC ISSUE: the template path should normally be relative to
            # the app's templates directory, such as accounts/login.html.
            return render(request, 'accounts/login.html', {'form':form}, status = 401)
        
# made changes here on 7 dec 2026
def signup(request):

    # yaha error aarha hai 
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
        # LOGIC ISSUE: GET is used to display the signup form, so status=405
        # incorrectly reports that the method is not allowed.
        # LOGIC ISSUE: the render template path should normally be relative
        # to the templates directory, such as accounts/signup.html.
        return render(request, 'accounts/signup.html', {'form':form}, status = 200)



    else :
        form = SignupForm()
        return render(request, 'accounts/signup.html', {'form':form}, status = 405)


   
        # LOGIC ISSUE: form is used below before it is created for a POST
        # request. It should be built from request.POST before form.is_valid().
        
            # we can make this session thing jab hame singup se direct dashboard wale pr bhejna ho 
            # tab ham session bana denge yhn se hee
            # request.session['username'] = form.cleaned_data['username']
            # request.session['role'] = form.cleaned_data['role']
            # return redirect(get_details(user.id))
            # dusre page pe redirect karana hai
            # return HttpResponse("Signup Successfully")
            
        
       
            # LOGIC ISSUE: creating a new empty form here discards the
            # validation errors from the submitted form.
            
            # LOGIC ISSUE: the render template path should normally be relative
            # to the templates directory, such as accounts/signup.html.
            
        

def logout(request):
    #yhn pr mai banaunga lougut ka basically flush session
    if request.method != "POST":
        # LOGIC ISSUE: redirect() expects a URL/path or URL name, not a
        # template filename. Use a named URL or render the template instead.
        return render(request,'accounts/dashboard.html')
    else:
        #this function is used for clearing data form the sessions
        request.session.flush()
        return redirect("login")
    


def dashboard(request):
    role = request.session.get('role')
    # yaha humne pehle username liya hai jisse hum filter kara skate
    username = request.session.get('username')
    

    if role == "student":
        # Student ko session ke username se ek single record ki tarah fetch kar rahe hain.
        # get_object_or_404 use isliye kiya hai taaki .get() wale lookup ke liye
        # QuerySet ki wajah se ValueError na aaye aur invalid student par 404 mile.
        student = get_object_or_404(Students, stud_name=username)
        context = {
            # Template dashboard complaint list ke liye 'complaints' context key expect karta hai.
            # Single student object se sirf usi student ki complaints filter kar rahe hain.
            'complaints': Complaint.objects.filter(student=student)
        }
        return render(request,'accounts/student_dashboard.html',context)

    elif role == "mentor":
        # template ko data dena padta hai: jo naam yahan dictionary mein denge,
        # wahi naam template ke {% for %} loops mein milenge
        # yaha ek mentor ko fetch kar rhe hai jisse aage student mai filter karenge
        # get se primary key hi aati hai toh mentor ki id hi milegi humko jo ki aage filter karegi students ko 
        mentor = get_object_or_404(Mentors, mentor_name=username)
        context = {
            'students' : Students.objects.filter(mentor=mentor)
        }
        return render(request,'accounts/mentor_dashboard.html', context)

    elif role == "admin":
        # template ko data dena padta hai: jo naam yahan dictionary mein denge,
        # wahi naam template ke {% for %} loops mein milenge
        context = {
            'students': Students.objects.all(),
            'mentors': Mentors.objects.all(),
            'complaints': Complaint.objects.all(),
        }
        return render(request,'accounts/admin_dashboard.html', context)

    else :
        return HttpResponse("Unauthenicated" , status=403)

    # LOGIC ISSUE: an unknown or missing role reaches the end of the view and
    # returns None, but every Django view must return an HttpResponse.


def admin_mentor_assign(request):
    if request.method != "POST":
        return JsonResponse({"error": "Only POST request is allowed"}, status=405)

    else:
        # form = LoginForm(request.POST)
            # if form.cleaned_data['role'] == "admin":
        
            # .get() use kiya taaki session mein role na ho toh KeyError na aaye
            if request.session.get('role') != "admin":
                return HttpResponse("Forbidden Case", status=403)
        
            # IDs ab URL se nahi aate: form ke <select name="student_id"> aur
            # <select name="mentor_id"> se request.POST mein aate hai
            student_id = request.POST.get('student_id', '')
            mentor_id = request.POST.get('mentor_id', '')
            if not (student_id.isdigit() and mentor_id.isdigit()):
                return JsonResponse({"error": "student_id and mentor_id are required"}, status=400)
        
            # dono records database mein hone chahiye, warna 404
            student = get_object_or_404(Students, id=student_id)
            mentor = get_object_or_404(Mentors, mentor_id=mentor_id)
        
            # mentor ek ForeignKey hai, isliye Mentors object dena padta hai, sirf number nahi
            student.mentor = mentor
            student.save()
        
            # assign hone ke baad wapas dashboard pe bhej do
            return redirect("dashboard")





# csrf_exempt ka matlab hai is view par CSRF check temporarily skip karna.
# Postman se testing karte waqt CSRF token nahi hota, isliye yeh kaam aata hai.
# Production mein ise avoid karke proper CSRF token use karna safer hota hai.


# this is also not needed for now as signup form is not used and will be signup 
# using SignupForm and LoginForm in the future in signup and login views respectively

# @csrf_exempt
# def create_student(request):
#     # request ek HttpRequest object hai jisme method aur user ka data hota hai.
#     if request.method == "POST":
#         # POST body se student form bana rahe hai.
#         # POST ka use database mein naya record create karne ke liye hota hai.
#         form = SignupForm(request.POST)

#         # Form ke fields aur model rules check kar rahe hai.
#         if form.is_valid():
#             # Valid form ko database mein save kar rahe hai.
#             form.save()

#             # Har Django view ko HttpResponse return karna zaroori hai.
#             return HttpResponse("form is saved")

#     else:
#         # GET request mein user ne abhi data submit nahi kiya,
#         # isliye empty form object bana rahe hai.
#         form = SignupForm()

#         # Is project mein abhi HTML form ki jagah simple text response bhej rahe hai.
#         return HttpResponse("post was not there with the request")

#     # Agar POST form invalid ho, toh pehle function None return kar raha tha.
#     # Isi wajah se Django ka error aata hai:
#     # "The view did not return an HttpResponse object. It returned None instead."
#     # Form errors ko response mein dikha rahe hai.
#     return HttpResponse(form.errors.as_text(), status=400)

# not needed for now 
# @csrf_exempt
# def create_mentor(request):
#     # Mentor create karne ke liye POST request check kar rahe hai.
#     if request.method == "POST":
#         # Request ke POST data se mentor form bana rahe hai.
#         form = SignupForm(request.POST)

#         # Invalid data ko database mein save nahi karna chahiye.
#         if form.is_valid():
#             form.save()
#             return HttpResponse("Mentor form is saved ab solve kariye")

#     else:
#         # GET request mein koi mentor data submit nahi hua.
#         form = SignupForm()
#         return HttpResponse("post was not there with the request")

#     # Invalid POST par None return hone se bachne ke liye response bhej rahe hai.
#     return HttpResponse(form.errors.as_text(), status=400)




@csrf_exempt
def get_details(request, pk):
    # GET ka use data read/fetch karne ke liye hota hai.
    if request.method != "GET":
        # 405 ka matlab hai: request method allowed nahi hai.
        return JsonResponse(
            {"error": "Only GET request is allowed"},
            status=405,
        )

    # pk URL se aane wala integer primary-key parameter hai.
    # student_id=pk ka matlab hai jis student ki id pk hai,
    # uske complaints filter karo.

    else :
        
        complaints = Complaint.objects.filter(student_id=pk).values(
            "id",
            "title",
            "description",
            "category",
            "status",
            "created_at",
        )

        # filter() QuerySet return karta hai, jo database results ka collection hai.
        # values() har record ko dictionary jaisa result banata hai.
        # list() isliye use kiya hai kyunki QuerySet directly JSON serializable nahi hota.
        # Dictionary ke andar list bhejne se JsonResponse safe=True ke saath kaam karta hai.
        # LOGIC ISSUE: the template path should normally be relative to the
        # templates directory, such as accounts/student_details.html.
        return render(request, 'accounts/student_details.html', {'complaints':complaints})


@csrf_exempt
def mentor_change_status(request, sk, ck, status):
    # Yeh function abhi sirf declare kiya gaya hai; status-change logic abhi likhna baaki hai.
    # pass ka matlab hai: function ko temporarily empty rakhna.
    if request.method != "PUT":
        return JsonResponse({"error":"only put is allowed"}, status = 405)

    else:
        #/mentor//<sk>/<ck>/<status:str>/
        # sk = student_id, ck = complaint_id, status = new_status
        # students = Students.objects.filter(id = sk)
        # added this line on 5 dec 2026
        # LOGIC ISSUE: direct indexing raises KeyError if the session has no
        # role, so an unauthenticated user is not handled by this branch.
        if request.session['role'] == "mentor":

            complaints_show_pre = Complaint.objects.filter(id = ck, student_id = sk).values(
                    "id",
                    "title",
                    "description",
                    "category",
                    "status",
                    "created_at",
                )
            list1 = list(complaints_show_pre)
    
            complaints = Complaint.objects.filter(id = ck, student_id = sk)
            # status ko validate kar rahe hai ki yeh Complaint.Status ke valid values mein se hai ya nahi.
            if status not in Complaint.Status.values:
                return JsonResponse({"error": "Invalid status"}, status=400)
            complaints.update(status = status)
    
            complaints_show_post = Complaint.objects.filter(id = ck, student_id = sk).values(
                            "id",
                            "title",
                            "description",
                            "category",
                            "status",
                            "created_at",
            )
            list2 = list(complaints_show_post)
    
            # LOGIC ISSUE: the template path should normally be relative to
            # the templates directory, such as accounts/student_details.html.
            return render(request, 'accounts/student_details.html', {'complaint':complaints_show_post})

        else: 
            # LOGIC ISSUE: the request method is PUT here, so the failure is
            # caused by the user's role, not by an invalid HTTP method.
            # Returning 405 and saying "only put is allowed" is misleading;
            # this should represent a permission failure.
            return JsonResponse({"error":"only put is allowed"}, status = 405)


