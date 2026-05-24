from main.run_chat_flow import run_chat_flow
from main.run_login_flow import run_loging_flow
from functions.gemini_watermark_remover import remove_gemini_images_watermark

def main():
    
    print('Choose')

    # input_val = int(input('>>'))
    input_val = 2
    
    
    match input_val:
        case 0:
            run_loging_flow()
        case 1:
            run_chat_flow()
        case 2:
            remove_gemini_images_watermark()
    


if __name__ == "__main__":
    main()
