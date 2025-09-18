import os
import json
from serpapi import GoogleSearch

def lambda_handler(event, context):
    """
    Lambda handler to perform a site-specific web search and return formatted snippets.
    """
    query = event['parameters'][0]['value']

    print(f"Performing Snowflake Docs search for query: {query}")

    params = {
        "api_key": "76e990e7561b98664d13e1555a722bb266ac76d684562da3c745cb89ca210cd4",
        "engine": "google",
        "q": f"{query} site:docs.snowflake.com",
        "google_domain": "google.com",
        "gl": "us",
        "hl": "en"
    }

    try:
        search = GoogleSearch(params)
        results = search.get_dict()

        organic_results = results.get("organic_results", [])
        
        if not organic_results:
            answer = "No relevant documents were found for this query."
        else:
            formatted_sources = []
            for i, result in enumerate(organic_results[:5]): # Top 5 results
                snippet = result.get("snippet", "No snippet available.")
                link = result.get("link")

                formatted_sources.append(
                    f"Source [{i+1}]: {snippet.replace('\n', ' ').strip()}\nLink: {link}"
                )
            
            answer = "\n\n".join(formatted_sources)

        response_body = {
            "application/json": {
                "body": json.dumps({"search_result": answer})
            }
        }

        action_response = {
            'actionGroup': event['actionGroup'],
            'apiPath': event['apiPath'],
            'httpMethod': event['httpMethod'],
            'httpStatusCode': 200,
            'responseBody': response_body
        }

        return {'response': action_response}

    except Exception as e:
        print(f"Error during search: {e}")