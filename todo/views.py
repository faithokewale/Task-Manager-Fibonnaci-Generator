from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

# Fibonacci Generator logic
def fibonacci_generator(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# The View function to handle the webpage request
def fibonacci_view(request):
    series = []
    num_terms = None
    error_message = None

    # Check if the user submitted the HTML form
    if request.method == "POST":
        user_input = request.POST.get("num_terms", "").strip()
        
        try:
            num_terms = int(user_input)
            if num_terms <= 0:
                error_message = "Please enter a positive number greater than 0."
            else:
                # Run the generator and turn it into a readable list
                series = list(fibonacci_generator(num_terms))
        except ValueError:
            error_message = "Invalid input. Please enter a valid whole number."

    # Send the data over to our HTML template
    context = {
        "series": series,
        "num_terms": num_terms,
        "error_message": error_message,
    }
    return render(request, "todo/fibonacci.html", context)


# View 1: Display all tasks and handle adding new ones
def todo_list_view(request):
    # Fetch all tasks from PostgreSQL, sorted by the newest first
    tasks = Task.objects.all().order_by('-created_at')

    if request.method == "POST":
        task_text = request.POST.get("task", "").strip()
        if task_text:
            # Insert the new task directly into PostgreSQL using the ORM
            Task.objects.create(task=task_text)
        return redirect('todo_list')

    context = {'tasks': tasks}
    return render(request, 'todo/todo_list.html', context)


# View 2: Toggle a task between Completed and Not Completed
def toggle_task_view(request, task_id):
    # Find the specific task by its ID, or throw a 404 error if it doesn't exist
    task = get_object_or_404(Task, id=task_id)
    
    # Flip the boolean value (True becomes False, False becomes True)
    task.completed = not task.completed
    task.save()  # Save the updated change back to PostgreSQL
    
    return redirect('todo_list')

# View 3: Delete a task entirely from PostgreSQL
def delete_task_view(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()  # This runs a SQL 'DELETE FROM' command automatically
    return redirect('todo_list')

# View 4: Edit an existing task's text
def edit_task_view(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == "POST":
        new_text = request.POST.get("task", "").strip()
        if new_text:
            task.task = new_text
            task.save()  # Runs a SQL 'UPDATE' command automatically
            return redirect('todo_list')

    context = {'task': task}
    return render(request, 'todo/edit_task.html', context)