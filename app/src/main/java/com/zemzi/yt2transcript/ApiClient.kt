package com.zemzi.yt2transcript

import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory

object ApiClient {

    // Backend URL deployment के बाद यहाँ सेट होगा
    private const val BASE_URL = "https://YOUR-BACKEND-URL/"

    val apiService: ApiService by lazy {
        Retrofit.Builder()
            .baseUrl(BASE_URL)
            .addConverterFactory(GsonConverterFactory.create())
            .build()
            .create(ApiService::class.java)
    }
}
