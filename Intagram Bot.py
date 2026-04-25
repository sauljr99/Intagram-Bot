#the code below allows us to download
#Instagram Profile Picture of a stranger or friend:

import instaloader
ig = instaloader.Instaloader()
dp = input("Enter Insta username: ")
ig.download_profile(dp, profile_pic_only=True)