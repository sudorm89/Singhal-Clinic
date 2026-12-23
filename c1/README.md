# Singhal Clinic website

Seven-page Flask website for a local preview.

## Run on Windows

```powershell
cd K:\BUSINESS\c1
python main.py
```

The first run creates a local Python environment and installs Flask. After setup, the terminal prints `http://127.0.0.1:5000`; click it or paste it into your browser. Keep the terminal window open while using the site and press Ctrl+C to stop it. The appointment enquiry form opens a prefilled WhatsApp message; the website does not save form details. The contact page can copy the clinic address, and the doctor page has a print-friendly first-visit checklist. A live open/closed status uses the clinic’s supplied Delhi hours. The photos are illustrative and do not show the actual doctor or clinic.

The Reviews page and homepage link to the clinic's Google listing and its review form. Reviews open on Google so readers can see each post in context. The review request is neutral and welcomes honest feedback; the site does not store reviews or filter out lower ratings. The displayed 5.0 rating was supplied for this demo, so check it against the clinic's current Google profile before publishing.

To show live Google review cards inside the Reviews page, add a Google Maps Platform API key to `google_maps_api_key.txt` in this folder and restart `main.py`. Enable Maps JavaScript API and Places UI Kit in Google Cloud, restrict the key to this website's HTTP referrers, and enable billing. Google currently lists 10,000 monthly no-cost requests for the Places UI Kit Essentials SKU; requests above the free cap can be charged. Its no-billing demo key does not support review data. Keep the key restricted because browsers can see it.

## Put the site online for free

The project includes `render.yaml` for Render's free Flask service. Render gives the site a public `onrender.com` address and TLS. Free services sleep after 15 minutes without traffic, so the first visit after a quiet period can take longer to load. A custom domain costs extra to register.

1. Create a GitHub account if needed, then create a **private** repository for this project. Upload the files in this folder; leave out `.venv` and `google_maps_api_key.txt`.
2. Sign in to Render, choose **New → Blueprint**, connect the GitHub repository, and apply the `render.yaml` configuration. Choose the Free instance when prompted.
3. After Render finishes deploying, open the public URL it shows. Share that link with the clinic.

The GitHub repository can stay private while the deployed website is public. If you later add a Google Maps API key, put it in Render's environment variables as `GOOGLE_MAPS_API_KEY`, then redeploy. Do not upload the local key file to GitHub.

## Update the health-camp notice

Open `camp_notice.json` in Notepad. Set `active` to `true`, then edit `title`, `date`, `message`, and `updated_on`. Save the file and refresh the Health Camps page; the notice is read again on each page request, so a server restart is not needed. When a camp is no longer current, set `active` back to `false` and clear its date.
