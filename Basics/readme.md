# Commands To kickstart Project

1. pip install _django_
2. django-admin startproject _project_
   - cd _project_
3. python manage.py runserver
   - run project at http://127.0.0.1:8000/ (default)
4. python manage.py runserver 0.0.0.0:5000
   - run project at http://127.0.0.1:5000/

## Commands Used in Project

1. python manage.py startapp _app_
   - Creates app (folder) inside project
   - We have to add all created apps (name) in project/settings.py INSTALLED_APPS list

2. python manage.py makemigrations
   - To do migrations after creating or changing models of an app
3. python manage.py migrate
   - To register the model into database (sqlite default for django) after migrations

4. python manage.py shell
   - To interact with django, databases etc.

   *Operations on Student database is to be done acc. to schema defined in model*

   ### 1. CREATE Operation
   ```
   (env) PS C:\Users\jiten\CodeSpace\Django\Basics> python manage.py shell

   >>> from home.models import *
   >>> student = Student(name="jitu", age=23, email="jitu@hotmail.com", address="mathura")
   >>> student.save()
   >>> student
   <Student: Student object (1)>
   ```

   ```
   >>> student = Student.objects.create(name="satish",age=25,email="satish@yahoo.com", address="madgaon")
   >>> student
   <Student: Student object (2)>
   ```

   ```
   >>> stu_dict={"name":"purav","age":27,"email":"purav@gmail.cm","address":"patna"}
   >>> Student.objects.create(**stu_dict)
   <Student: Student object (3)>
   ```

   ### 2. READ Operation
   ```
   >>> Student.objects.all() 
   <QuerySet [<Student: Student object (1)>, <Student: Student object (2)>, <Student: Student object (3)>]>
   ```
   - After adding a dunder str method in model to give name for identification
   ```
   >>> from home.models import *
   >>> Student.objects.all()
   <QuerySet [<Student: jitu>, <Student: satish>, <Student: purav>]>
   ```

   ```
   >>> for entry in Student.objects.all():
         print(f"Student: {entry.name}")
    
   Student: jitu
   Student: satish
   Student: purav
   ```

   ```
   >>> stu=Student.objects.get(id=2) 
   >>> stu
   <Student: satish>
   ```

   ```
   >>> stu=Student.objects.filter(id=5)
   >>> stu
   <QuerySet []>
   ```

   ### 3. UPDATE Operation
   ```
   >>> stu=Student.objects.get(id=2)   
   >>> stu.name="Jitendra"
   >>> stu.age=22
   >>> stu.save()
   >>> stu
   <Student: Jitendra>
   ```

   ```
   >>> Student.objects.filter(id=2).update(name="Deepak")
   1
   >>> Student.objects.all()
   <QuerySet [<Student: jitu>, <Student: Deepak>, <Student: purav>]>
   ```

   ### 4. DELETE Operation
   ```
   >>> Student.objects.get(id=2).delete()
   (1, {'home.Student': 1})
   >>> Student.objects.all()
   <QuerySet [<Student: jitu>, <Student: purav>]>
   ```

   ```
   >>> Student.objects.all().delete()
   (2, {'home.Student': 2})
   >>> Student.objects.all()
   <QuerySet []>
   ```

   ### Note
   - *Anything file which uses django and project related libraries, we can't run it directly. These type of utility files also run inside shell*
   - for more info about django shell visit https://docs.djangoproject.com/en/5.2/ref/django-admin/ 


5. 
