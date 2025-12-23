from flask import Flask, render_template, request, redirect, url_for
import json

app = Flask(__name__)


@app.route("/")
def index():
    with open("blog_posts.json", "r") as f:
        blog_posts = json.load(f)
    return render_template("index.html", posts=blog_posts)


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":

        author = request.form.get("author")
        title = request.form.get("title")
        content = request.form.get("content")

        with open("blog_posts.json", "r") as f:
            blog_posts = json.load(f)

        new_id = max([post["id"] for post in blog_posts]) + 1 if blog_posts else 1

        new_post = {
            "id": new_id,
            "author": author,
            "title": title,
            "content": content,
            "likes": 0,
        }

        blog_posts.append(new_post)

        with open("blog_posts.json", "w") as f:
            json.dump(blog_posts, f, indent=4)

        return redirect(url_for("index"))

    return render_template("add.html")


@app.route("/delete/<int:post_id>")
def delete(post_id):

    with open("blog_posts.json", "r") as f:
        posts = json.load(f)
        posts = [post for post in posts if post["id"] != post_id]

    with open("blog_posts.json", "w") as f:
        json.dump(posts, f, indent=4)

    return redirect(url_for("index"))


@app.route("/update/<int:post_id>", methods=["GET", "POST"])
def update(post_id):

    with open("blog_posts.json", "r") as f:
        blog_posts = json.load(f)

    updated_post = next((p for p in blog_posts if p["id"] == post_id), None)
    if updated_post is None:
        return "Post not found", 404

    if request.method == "POST":
        updated_post["author"] = request.form.get("author")
        updated_post["title"] = request.form.get("title")
        updated_post["content"] = request.form.get("content")

        with open("blog_posts.json", "w") as f:
            json.dump(blog_posts, f, indent=4)

        return redirect(url_for("index"))

    return render_template("update.html", post=updated_post)


@app.route("/like/<int:post_id>")
def like(post_id):
    with open("blog_posts.json", "r") as f:
        blog_posts = json.load(f)

    post_to_like = next((post for post in blog_posts if post["id"] == post_id), None)
    if post_to_like:
        if "likes" not in post_to_like:
            post_to_like["likes"] = 0
        post_to_like["likes"] += 1

    with open("blog_posts.json", "w") as f:
        json.dump(blog_posts, f, indent=4)

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
