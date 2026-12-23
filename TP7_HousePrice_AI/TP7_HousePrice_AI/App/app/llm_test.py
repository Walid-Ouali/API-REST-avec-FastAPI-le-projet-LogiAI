import requests
url = &quot;http://localhost:11434/api/chat&quot;
payload = {
&quot;model&quot;: &quot;qwen2.5:1.5b&quot;,
&quot;messages&quot;: [
{&quot;role&quot;: &quot;user&quot;, &quot;content&quot;: &quot;Explique en une phrase ce qu&#39;est un logement immobilier.&quot;}
],
&quot;stream&quot;: False
}
response = requests.post(url, json=payload, timeout=120)
response.raise_for_status()
result = response.json()
print(result[&quot;message&quot;][&quot;content&quot;])