from django.shortcuts import render
from .models import *
import soundfile as sf
import numpy as np
import pandas as pd
from scipy import stats
from django.http import JsonResponse
from .train_model import trains,extract_features
import joblib
import librosa
# Create your views here.
DATA_DIR = "data"
MODEL_PATH = "cry_model.pkl"
model = joblib.load(MODEL_PATH)

def extract_features_from_upload(file):
    """Extract MFCC features from uploaded audio file."""
    y, sr = librosa.load(file, sr=None)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=20)
    return np.mean(mfcc.T, axis=0).reshape(1, -1)

def logic(request):
    username=request.session.get('myname')
    password=request.session.get('mypass')
    email=request.session.get('mymail')
    
    data={
        'username':username,
        "password":password,
        "email":email,
    }
    return render(request,"logic/logic.html",data)

def decode(request):
    allfiles=[]
    myout=dict()
    if 'audio-files' not in request.FILES:
        return render(request,'logic/logic.html',{"err":'*No files selected'})
    
    audio_files=request.FILES.getlist('audio-files')
    if len(audio_files) == 0:
            return render(request,'logic/logic.html',{"err":'*No files selected'})
    username=request.session.get('myname')
    for file in audio_files:
        # 6. Return response (or render template)
        # trains(DATA_DIR,extract_features)
        features =  extract_features_from_upload(file)
        prediction = model.predict(features)[0]
        upload_obj=UploadedFile.objects.create()
        upload_obj.file=file
        
        upload_obj.prediction=prediction
        upload_obj.uploaded_by=username
        upload_obj.save()

        allfiles.append(upload_obj.id)


    for i in allfiles:
        upload_obj=UploadedFile.objects.get(id=i)
        prediction=upload_obj.prediction
        myout[i]=prediction
    data={'output':myout}

    return render(request,"logic/output.html",data)


    # return JsonResponse({
    #             "message": "Prediction successful",
    #             "cry_reason": myout
    #         })
    
    #     # data, samplerate = sf.read(file)


    #     # audio_array = np.array(data).flatten()

    #     # df = pd.DataFrame(audio_array, columns=["amplitude"])


    #     # df.dropna(inplace=True)  # remove NaNs
    #     # df = df[df["amplitude"] != 0]  # remove pure silence
    #     # df = df.reset_index(drop=True)  # reset index after cleaning

    #     # df["amplitude"] = (df["amplitude"] - df["amplitude"].mean()) / df["amplitude"].std()


    #     # return JsonResponse({
    #     #     "message": "Audio processed successfully",
    #     #     "length": len(df),
    #     #     "sample_rate": samplerate,
    #     #     "preview": df["amplitude"].head(len(df)).tolist()  # send first 10 values
    #     # })
    
    # return render(request,"login/login.html",{"err":''})