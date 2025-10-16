$baseUrl = "http://127.0.0.1:3000"

#  Health check
$response = Invoke-RestMethod -Uri "$baseUrl/health" -Method GET
Write-Host "`nHealth check:" ($response | ConvertTo-Json)

# Items publik
$response = Invoke-RestMethod -Uri "$baseUrl/items" -Method GET
Write-Host "`nItems:" ($response | ConvertTo-Json)

# Login user
$body = @{ email="user1@example.com"; password="pass123"} | ConvertTo-Json
$response = Invoke-RestMethod -Uri "$baseUrl/auth/login" -Method POST -Body $body -ContentType "application/json"
$user_access_token = $response.access_token
$user_refresh_token = $response.refresh_token
Write-Host "`nUser tokens:" "Access:" $user_access_token

# Login admin
$body = @{ email="admin@example.com"; password="admin123"} | ConvertTo-Json
$response = Invoke-RestMethod -Uri "$baseUrl/auth/login" -Method POST -Body $body -ContentType "application/json"
$admin_access_token = $response.access_token
$admin_refresh_token = $response.refresh_token
Write-Host "`nAdmin tokens:" "Access:" $admin_access_token

# Refresh token user
$response = Invoke-RestMethod -Uri "$baseUrl/auth/refresh" -Method POST -Headers @{Authorization="Bearer $user_refresh_token"}
$user_access_token = $response.access_token
$user_refresh_token = $response.refresh_token

# Refresh token admin
$response = Invoke-RestMethod -Uri "$baseUrl/auth/refresh" -Method POST -Headers @{Authorization="Bearer $admin_refresh_token"}
$admin_access_token = $response.access_token
$admin_refresh_token = $response.refresh_token

# Update profil admin
$body = @{ name="Admin Updated"; email="admin_new@example.com" } | ConvertTo-Json
$response = Invoke-RestMethod -Uri "$baseUrl/profile" -Method PUT -Headers @{Authorization="Bearer $admin_access_token"} -Body $body -ContentType "application/json"
Write-Host "`nProfile updated (admin):" ($response | ConvertTo-Json)

# Negative test user
$body = @{ name="Hacker User"; email="hacker@example.com" } | ConvertTo-Json
try {
    $response = Invoke-RestMethod -Uri "$baseUrl/profile" -Method PUT -Headers @{Authorization="Bearer $user_access_token"} -Body $body -ContentType "application/json"
    Write-Host "`nUser profile update response:" ($response | ConvertTo-Json)
} catch {
    Write-Host "`nExpected error for user updating profile:" $_.Exception.Message
}
