# Social Media Api

## Description
This project allows you to create profile, subscribe/unsubscribe other profiles, create posts, like/unlike posts and more.

DB structure:
![Database structure](documentation/social-media-api.drawio.png)

User register:
![User register](documentation/user_register.PNG)

User manage
![User manage](documentation/user_manage.PNG)

Profile manage
![Profile manage](documentation/profile_manage.PNG)

Profile list
![Profile list](documentation/profile_list.PNG)

Profile detail
![Profile detail](documentation/profile_detail.PNG)

Post list
![Post list](documentation/post_list.PNG)

Post schedule
![Post schedule](documentation/post_schedule.PNG)

Post detail
![Post detail](documentation/post_detail.PNG)

Comment list
![Comment list](documentation/comment_list.PNG)

Comment detail
![Comment detail](documentation/comment_detail.PNG)

Like list
![Like list](documentation/like_list.PNG)

Like detail
![Like detail](documentation/like_detail.PNG)

Token obtain
![Token obtain](documentation/token_obtain.PNG)

Token verify
![Token verify](documentation/token_verify.PNG)

Token refresh
![Token refresh](documentation/token_refresh.PNG)

Token blacklist
![Token blacklist](documentation/token_blacklist.PNG)

## Features

- JWT Authentication
- Documentation at `/api/schema/swagger-ui/`
- Managing posts and followings
- Creating posts at chosen time
- Creating and managing own profile
- Add likes and comments to posts
- Follow and unfollow to other profiles

## Installation
1. Clone the repository - `git clone https://github.com/bknyrik/social-media-api.git`;
2. Create the virtual environment - `python -m venv .venv`;
3. Activate the virtual environment:
    - Windows - `.venv\Scripts\activate`;
    - macOS/Linux - `source .venv/Scripts/activate`.
4. Install all dependencies - `pip install -r requirements.txt`
5. Add `.env` file according to the `.env.sample` template. Note: If you are going to launch project in the Docker container,

## Run with Docker
Build and up containers - `docker-compose up --build -d`

Also don't forget to create superuser in the docker container with app:
`python manage.py createsuperuser`.

## Getting access

- register user via `/api/user/register/`
- manage user via `/api/user/me/`
- obtain access and refresh token via `api/user/token/obtain/`
- refresh access token via `api/user/token/refresh/`
- verify token via `api/user/token/verify/`
- add token to blacklist via `api/user/token/blacklist/`
- get list with profiles via `api/content/profiles/`
- get profile by `pk` via `api/content/profiles/{pk}/`
- get list with posts via `api/content/posts/`
- get post by `pk` via `api/content/posts/{pk}/`
- get list with comments via `api/content/comments/`
- get comment by `pk` via `api/content/comments/{pk}/`
- get list with likes via `api/content/likes/`
- get like by `pk` via `api/content/likes/{pk}/`
- get list with hashtags via `api/content/hashtags/`
- get hashtag by `pk` via `api/content/hashtags/{pk}/`
- manage user profile via `api/content/me-profile/`

## Contact
Email: knyrikkolesnichenko2004@gmail.com
