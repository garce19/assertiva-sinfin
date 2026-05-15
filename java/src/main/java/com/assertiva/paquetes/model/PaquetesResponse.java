package com.assertiva.paquetes.model;

import java.util.List;

public class PaquetesResponse {

    private String sinFinCodificacion;
    private List<List<Object>> sinFinResumen;

    public PaquetesResponse(String sinFinCodificacion, List<List<Object>> sinFinResumen) {
        this.sinFinCodificacion = sinFinCodificacion;
        this.sinFinResumen = sinFinResumen;
    }

    public String getSinFinCodificacion() {
        return sinFinCodificacion;
    }

    public List<List<Object>> getSinFinResumen() {
        return sinFinResumen;
    }
}
