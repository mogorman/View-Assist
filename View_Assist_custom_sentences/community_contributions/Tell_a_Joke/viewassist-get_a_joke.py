import requests

@service(supports_response="optional")
def viewassist_tell_a_joke(safe=True, return_response=True):
    """yaml
    name: tell a joke
    description: Gets a response from joke API
    fields:
      safe:
        description: should the joke be safe or not
        example: True
        required: false
    """
    extra = ''
    if safe:
        extra = '&blacklistFlags=nsfw,racist,sexist,explicit,religious'
    url = f"https://v2.jokeapi.dev/joke/Any?format=txt{extra}"
    joke = task.executor(requests.get, url).text
    log.error(f"joke: {url}  {joke}")

    return { "joke": joke }
