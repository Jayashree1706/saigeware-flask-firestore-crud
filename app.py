from flask import Flask, request, jsonify
from firebase_config import db
import uuid
from datetime import datetime

app = Flask(__name__)
COLLECTION = "Customer"

def success_response(data=None, message="Success", status=200):
    return jsonify({"status": "success", "message": message, "data": data}), status

def error_response(message="Error", status=400):
    return jsonify({"status": "error", "message": message}), status

@app.route("/customers", methods=["POST"])
def create_customer():
    data = request.get_json()
    for field in ["name", "email", "phone"]:
        if not data.get(field):
            return error_response(f"'{field}' is required.", 400)

    existing = db.collection(COLLECTION).where("email", "==", data["email"]).get()
    if existing:
        return error_response("Customer with this email already exists.", 409)

    customer_id = str(uuid.uuid4())
    customer = {
        "customer_id": customer_id,
        "name": data["name"],
        "email": data["email"],
        "phone": data["phone"],
        "address": data.get("address", ""),
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat()
    }
    db.collection(COLLECTION).document(customer_id).set(customer)
    return success_response(customer, "Customer created successfully.", 201)

@app.route("/customers", methods=["GET"])
def get_customers():
    email = request.args.get("email")
    name = request.args.get("name")
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 5))

    query = db.collection(COLLECTION)
    if email:
        query = query.where("email", "==", email)
    elif name:
        query = query.where("name", "==", name)

    query = query.order_by("created_at")
    offset = (page - 1) * limit
    docs = query.offset(offset).limit(limit).stream()
    customers = [doc.to_dict() for doc in docs]

    return success_response({"page": page, "limit": limit, "count": len(customers), "customers": customers})

@app.route("/customers/<customer_id>", methods=["GET"])
def get_customer(customer_id):
    doc = db.collection(COLLECTION).document(customer_id).get()
    if not doc.exists:
        return error_response("Customer not found.", 404)
    return success_response(doc.to_dict())

@app.route("/customers/<customer_id>", methods=["PUT"])
def update_customer(customer_id):
    doc_ref = db.collection(COLLECTION).document(customer_id)
    doc = doc_ref.get()
    if not doc.exists:
        return error_response("Customer not found.", 404)

    data = request.get_json()
    allowed_fields = ["name", "email", "phone", "address"]
    updates = {k: v for k, v in data.items() if k in allowed_fields}
    if not updates:
        return error_response("No valid fields to update.", 400)

    updates["updated_at"] = datetime.utcnow().isoformat()
    doc_ref.update(updates)
    return success_response(doc_ref.get().to_dict(), "Customer updated successfully.")

@app.route("/customers/<customer_id>", methods=["DELETE"])
def delete_customer(customer_id):
    doc_ref = db.collection(COLLECTION).document(customer_id)
    doc = doc_ref.get()
    if not doc.exists:
        return error_response("Customer not found.", 404)
    doc_ref.delete()
    return success_response(message="Customer deleted successfully.")

if __name__ == "__main__":
    app.run(debug=True, port=5000)