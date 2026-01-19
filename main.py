from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC



class ZoomMeetingAutoJoin():
    def __init__(self):
        self.username = "Dinesh kumar"
        self.url = "https://us05web.zoom.us/wc/join/83477481447?pwd=941533"
        options = webdriver.ChromeOptions()
        options.add_argument("--user-data-dir=C:/selenium_profile")
        options.add_argument("--profile-directory=Profile 1")

        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, 15)


    def open_url(self):
        try:
            input("Press Enter for join meeting")
            self.driver.get(self.url)
            # input()
        except Exception as e:
            print(f"An error when opning url: {e}")
            

    def join_meeting(self):
        use_mic_camera_btn_locator = (By.XPATH, "/html/body/div[6]/div/div/div/div[1]/div[2]/div/usermedia")
        mute_btn_locator = (By.CLASS_NAME, "preview-video__control-button")
        name_input_locator = (By.ID, "input-for-name")
        join_button_locator = (By.XPATH, '//*[@id="root"]/div/div[1]/div/div[2]/button')

        try:
            use_mic_camera_btn = WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(use_mic_camera_btn_locator))
            use_mic_camera_btn.click()
        except Exception as e:
            print(f"button not precent")

        try:
            mute_btn = self.wait.until(EC.presence_of_element_located(mute_btn_locator))

            aria_label = mute_btn.get_attribute("aria-label")
            print(aria_label)
            if aria_label.strip().lower() == "mute":
                mute_btn.click()
                print("mic was on -> Now muted")

        except Exception as e:
            print(f"Error {e}")
            print("Mic already muted -> No action taken")

        try:
            name_input = self.wait.until(EC.presence_of_element_located(name_input_locator))
            name_input.send_keys(self.username)

        except Exception as e:
            print("An error when filling name.")

        try:
            join_btn = self.wait.until(EC.presence_of_element_located(join_button_locator))
            join_btn.click()

        except Exception as e:
            print(f"An error when click on join button {e}")

        # try:
        #     WebDriverWait(self.driver, 10).until(EC.alert_is_present())
        #     alert = self.driver.switch_to.alert
        #     alert.accept()
        # except Exception as e:
        #     print(f"An error when handling alert: {e}")

        input("Press Enter for End meeting")
        print("Closing meeting...")
        self.driver.quit()
        print("Browser closed.")


    def main(self):
        self.open_url()

        self.join_meeting()


if __name__ == "__main__":
    obj = ZoomMeetingAutoJoin()
    obj.main()

    

