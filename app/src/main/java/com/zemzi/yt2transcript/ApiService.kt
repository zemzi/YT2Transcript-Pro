package com.zemzi.yt2transcript

import retrofit2.Call
import retrofit2.http.Body
import retrofit2.http.POST

data class TranscriptRequest(
    val url: String
)

data class TranscriptSegment(
    val text: String,
    val start: Double,
    val duration: Double
)

data class TranscriptResponse(
    val success: Boolean,
    val video_id: String? = null,
    val language: String? = null,
    val language_code: String? = null,
    val transcript: String? = null,
    val segments: List<TranscriptSegment>? = null,
    val total_segments: Int? = null,
    val error: String? = null
)

interface ApiService {

    @POST("transcript")
    fun getTranscript(
        @Body request: TranscriptRequest
    ): Call<TranscriptResponse>

}
