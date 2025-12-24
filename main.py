from fastapi import FastAPI, Request
from fastapi.responses import Response
from twilio.twiml.messaging_response import MessagingResponse
from model.cache import getState, setState, delState
from DAO.reviewDAO import insertUser ,get_reviews_by_product_id
app = FastAPI()

#webhoook
@app.post("/getMessageFromTwilio/whatsapp/webhook")
async def whatsapp_webhook(request: Request):

    form = await request.form()

    raw_num = form.get("From")              
    user_msg = form.get("Body")

    # Clean phone number
    phone = raw_num.replace("whatsapp:+91", "")

    # Get state from Redis
    state_data = getState(phone)
    state = None

    if state_data:
        state = state_data.get("state")

    response = MessagingResponse()

   #checks state in redis and replies 
    if state == "FIRST":
        response.message("Hey there! 👋 Thanks for taking time to review!")
        
        # Update state in Redis
        setState(phone, {
            **state_data,
            "state": "SECOND"
        })
        
        return Response(content=str(response), media_type="application/xml")


   
    elif state == "SECOND":
        response.message("Thanks for taking time to provide review! Have a great day 🙂")
        #lets write logic here to enter redis to db 
        insertUser(state_data,phone,user_msg)

        return Response(content=str(response), media_type="application/xml")
        #lets  

    
    else:
        response.message("Hello! Please click the review link to start your review.")
        return Response(content=str(response), media_type="application/xml")



#first route to trigger when message is sent stores data in redis wating to updatte state
@app.post("/cache-review")
async def cache_review(request: Request):
    payload = await request.json()

    encrypted_phone = payload.get("encryptedPhone")
    prod_id = payload.get("productId")
    name = payload.get("name")

    # decrypt phone
    # phone = decrypt(encrypted_phone)
    phone = encrypted_phone 

    #frst ever state fixed in redis
    setState(phone, {
        "state": "FIRST",
        "product_id": prod_id,
        "name": name
    })

    return {"cached": True, "message": "Redis state created"}



#route given to front-end 
@app.get("/get-reviews")
async def get_reviews(productId:str):

    
    review = get_reviews_by_product_id(productId)
    return review 
