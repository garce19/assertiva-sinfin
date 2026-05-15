package com.assertiva.paquetes.controller;

import com.assertiva.paquetes.model.PaquetesRequest;
import com.assertiva.paquetes.model.PaquetesResponse;
import com.assertiva.paquetes.service.PaquetesService;
import jakarta.validation.Valid;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/paquetes")
public class PaquetesController {

    private final PaquetesService paquetesService;

    public PaquetesController(PaquetesService paquetesService) {
        this.paquetesService = paquetesService;
    }

    /**
     * POST /api/paquetes/procesar
     *
     * Body: { "sinFinPaquetes": "aaacyyyyyyyybbuccaayy" }
     *
     * Response:
     * {
     *   "sinFinCodificacion": "a3c1y8b2u1c2a2y2",
     *   "sinFinResumen": [["a",5],["b",2],["c",3],["u",1],["y",10]]
     * }
     */
    @PostMapping("/procesar")
    public ResponseEntity<PaquetesResponse> procesar(@Valid @RequestBody PaquetesRequest request) {
        PaquetesResponse response = paquetesService.procesamientoPaquetes(request.getSinFinPaquetes());
        return ResponseEntity.ok(response);
    }
}
