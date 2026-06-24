# """
# Test Microsoft Graph Authentication.

# Purpose:
#     Verify that the application can successfully
#     authenticate against Microsoft Entra ID and
#     obtain a Microsoft Graph access token.
# """

# from src.services.graph_services import GraphService

# def test_graph_authentication() -> None:
#     """
#     Verify Graph authentication works.
#     """

#     graph_service = GraphService()

#     access_token = (
#         graph_service.get_access_token()
#     )

#     print("\n" + "=" * 60)
#     print("GRAPH AUTHENTICATION TEST")
#     print("=" * 60)

#     print(
#         f"Access Token Length: "
#         f"{len(access_token)}"
#     )

#     print(
#         f"Token Preview: "
#         f"{access_token[:50]}..."
#     )

#     print(
#         "\n✅ Graph authentication "
#         "successful"
#     )

#     assert access_token is not None
#     assert len(access_token) > 0

from msal import PublicClientApplication

CLIENT_ID = "4cac812b-ddf4-43e9-92f9-d81b724f8d65"

app = PublicClientApplication(
    CLIENT_ID,
    authority="https://login.microsoftonline.com/common"
)

result = app.acquire_token_interactive(
    scopes=[
        "User.Read",
        "Calendars.Read"
    ],
    prompt="select_account"
)

print(result)