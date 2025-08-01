from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
import json
from .database import todo_collection
from django.views.decorators.csrf import csrf_exempt
from bson import ObjectId
from bson import json_util



# Create your views here.
@csrf_exempt

def test_route(request):
    return HttpResponse("This is the test route for Django")



@csrf_exempt
def add_new_user(request):
    if request.method == "POST":
        try:
            request_body = json.loads(request.body)
            name = request_body.get("name")
            email = request_body.get("email")
            password = request_body.get("password")
            if name and email and password:
                todo_collection.insert_one({
                "name": name,
                "email": email,
                "password": password
                })

            return JsonResponse({"message": "User added successfully!","success":True})

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Only POST method is allowed."}, status=405)



def convert_object_ids(data):
    if isinstance(data, dict):
        return {k: convert_object_ids(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [convert_object_ids(item) for item in data]
    elif isinstance(data, ObjectId):
        return str(data)
    else:
        return data


@csrf_exempt
def get_user(request):
    if request.method == "POST":
        try:
            request_body = json.load(request)
            email = request_body.get("email")
            password = request_body.get("password")
           
            user = todo_collection.find_one({"email": email, "password": password})
            if user:
                user = convert_object_ids(user)  # ✅ convert all ObjectIds to str
                return JsonResponse({"success": True, "message": "User Found Successfully", "user": user})
            else:
                return JsonResponse({"success": False, "message": "No User Found", "user": None})
            
        except Exception as e:
            print(e)
            return JsonResponse({"error": str(e)}, status=500)
        
    else:
        return JsonResponse({"error": "Only POST method is allowed."}, status=405)

    
    
    

@csrf_exempt
def add_new_todo(request):
    if request.method == "POST":
        try:
            request_body = json.loads(request.body)
            user_id = request_body.get("id")
            todo_text = request_body.get("todo")
            
            if not user_id or not todo_text:
                return JsonResponse({"success": False, "message": "Missing todo or user ID"}, status=400)

            # Build the todo object with generated ObjectId
            new_todo = {
                "_id": ObjectId(),
                "todo": todo_text
            }

            # Push the new todo into the user's todos array
            result = todo_collection.update_one(
                {"_id": ObjectId(user_id)},
                {"$push": {"todos": new_todo}}
            )

            if result.modified_count == 0:
                return JsonResponse({"success": False, "message": "User not found or todo not added"}, status=404)

            # Fetch the updated user
            updated_user = todo_collection.find_one({"_id": ObjectId(user_id)})
            updated_user["_id"] = str(updated_user["_id"])  # Convert main _id to string

            # Convert embedded ObjectIds to strings
            if "todos" in updated_user:
                for todo in updated_user["todos"]:
                    if "_id" in todo:
                        todo["_id"] = str(todo["_id"])

            return JsonResponse({
                "success": True,
                "message": "Todo added successfully",
                "user": updated_user
            })

        except Exception as e:
            print("Error adding todo:", e)
            return JsonResponse({"error": str(e)}, status=500)
    else:
        return JsonResponse({"error": "Only POST method is allowed."}, status=405)

    
@csrf_exempt
def delete_todo(request):
    if request.method == "POST":
        try:
            request_body = json.loads(request.body)
            user_id = request_body.get("id")
            todo_id = request_body.get("todoId")

            # Remove the todo item with the specific _id from the user's todos
            todo_collection.update_one(
                {"_id": ObjectId(user_id)},
                {"$pull": {"todos": {"_id": ObjectId(todo_id)}}}
            )

            # Get the updated user
            updated_user = todo_collection.find_one({"_id": ObjectId(user_id)})

            # Convert _id fields to strings for JSON serialization
            updated_user["_id"] = str(updated_user["_id"])
            updated_user["todos"] = [
                {**todo, "_id": str(todo["_id"])} for todo in updated_user.get("todos", [])
            ]

            return JsonResponse({
                "success": True,
                "message": "Todo deleted successfully",
                "user": updated_user
            })

        except Exception as e:
            print("Error deleting todo:", e)
            return JsonResponse({"error": str(e)}, status=500)
    else:
        return JsonResponse({"error": "Only POST method is allowed."}, status=405)
