from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# Requests waiting for approval
pending_requests = {}

# Passwords for each USB ID
USB_PASSWORDS = {
    "usb12345": "apZQVXUcgC8nuk4PTECvWiio5VtaW26A4iAN7UJvknM="
}

@app.route('/request_unlock', methods=['POST'])
def request_unlock():
    data = request.get_json()
    usb_id = data.get('usb_id')
    pending_requests[usb_id] = "pending"
    return jsonify({"status": "waiting"})

@app.route('/approve/<usb_id>')
def approve(usb_id):
    if usb_id in pending_requests:
        pending_requests[usb_id] = "approved"
        return "USB approved! You can close this page."
    return "Invalid USB ID."

@app.route('/approve_page/<usb_id>')
def approve_page(usb_id):
    html = f"""
    <h2>USB Unlock Request</h2>
    <p>USB ID: {usb_id}</p>
    <a href="/approve/{usb_id}" style="font-size:20px; color:green;">✅ Approve</a>
    """
    return render_template_string(html)

@app.route('/check_status/<usb_id>')
def check_status(usb_id):
    status = pending_requests.get(usb_id, "not_found")
    if status == "approved":
        return jsonify({"status": "approved", "password": USB_PASSWORDS.get(usb_id)})
    return jsonify({"status": status})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
