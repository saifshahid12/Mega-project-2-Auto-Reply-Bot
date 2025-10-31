import pyautogui
import pyperclip
import time
import google.generativeai as genai


# step 1 :click on the chrome icon at coordinate (1379, 1040)
pyautogui.click(1379, 1040)
time.sleep(1)   # wait for 1 second to ensure the click is registerd 

def is_last_message_from_sender(chat_log, sender_name="sender name here "):
    message=chat_log.strip().split("/2025] ")[-1]
    if sender_name in message:
        return True
    return False

while True:
    # gemini api key
    genai.configure(api_key="")

    # step 2: drag the mouse from (904, 245) to (1804 , 888) to select the text
    pyautogui.moveTo(904,245)
    pyautogui.dragTo(1804 ,888 , duration=1.0, button="left")   # drag  for 1 second 

    # step 3: copy the selected text from clickboard
    pyautogui.hotkey("ctrl", "c")
    pyautogui.click(1704 ,778)
    time.sleep(1)       # wait for 1 second to ensure the copy command is complete 
    pyautogui.click(1704, 788)

    # step 4: retrive the text from the clipboard and store it in a variable 
    chat_history = pyperclip.paste()

    # print the copy text to verify:
    print(chat_history)

    if is_last_message_from_sender(chat_history):

        model = genai.GenerativeModel("gemini-2.5-flash")

        # generate the message 

        message = model.generate_content([
            "you are a person name saify mughal who speak urdu and english .  you are from pakistan you analyze the chat history and respond like saify mughal and respond like a normal friend and have to keep the messsage short dont add the time and date at start of your message ",chat_history
        ])

        response_text = message.text if hasattr(message,"text") else str(message) 

        pyperclip.copy(response_text)

        pyautogui.click(1119, 953)

        pyautogui.hotkey("ctrl","v")

        pyautogui.press("enter")
