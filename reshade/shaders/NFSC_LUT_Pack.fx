// NFSC 21-LUT Filter Pack for ReShade (converted from NFSC LUT FILTER PACK)
#include "ReShadeUI.fxh"
#include "ReShade.fxh"

#define NFSC_LUT_TILESIZE 32
#define NFSC_LUT_TILEAMOUNT 32
#define NFSC_LUT_COUNT 21

uniform int fNFSC_LutSelector <
	ui_type = "combo";
	ui_items = "AMBERGLOW\0CINEMATICTONE\0CLASSICFADE\0COLORPOP\0DRAMATICVIBE\0HDR\0MATRIXDARK\0MATRIXLIGHT\0MONOCHROME\0PISSFILTER\0RETEX\0RICHFADE\0SANDSTORM\0SUMMERCONTRAST\0SUMMERFADE\0TEALORANGE\0THRILLER\0URBANMOTION\0VANILLA\0VERDANTTONE\0VIVID\0";
	ui_label = "NFSC LUT Filter";
	ui_tooltip = "Select one of the 21 NFSC LUT color grading filters.";
> = 0;

uniform float fNFSC_LutChroma < __UNIFORM_SLIDER_FLOAT1
	ui_min = 0.00; ui_max = 1.00;
	ui_label = "LUT Chroma Strength";
> = 1.00;

uniform float fNFSC_LutLuma < __UNIFORM_SLIDER_FLOAT1
	ui_min = 0.00; ui_max = 1.00;
	ui_label = "LUT Luma Strength";
> = 1.00;

texture texNFSCLutPack < source = "NFSC_LUT_Pack_21.png"; >
{
	Width = NFSC_LUT_TILESIZE * NFSC_LUT_TILEAMOUNT;
	Height = NFSC_LUT_TILESIZE * NFSC_LUT_COUNT;
	Format = RGBA8;
};
sampler SamplerNFSCLutPack { Texture = texNFSCLutPack; };

void PS_NFSC_LUT_Pack(float4 vpos : SV_Position, float2 texcoord : TEXCOORD, out float4 res : SV_Target0)
{
	float4 color = tex2D(ReShade::BackBuffer, texcoord.xy);
	float2 texelsize = 1.0 / NFSC_LUT_TILESIZE;
	texelsize.x /= NFSC_LUT_TILEAMOUNT;

	float3 lutcoord = float3((color.xy * NFSC_LUT_TILESIZE - color.xy + 0.5) * texelsize.xy, color.z * NFSC_LUT_TILESIZE - color.z);
	lutcoord.y /= NFSC_LUT_COUNT;
	lutcoord.y += (float(fNFSC_LutSelector) / NFSC_LUT_COUNT);
	float lerpfact = frac(lutcoord.z);
	lutcoord.x += (lutcoord.z - lerpfact) * texelsize.y;

	float3 lutcolor = lerp(
		tex2D(SamplerNFSCLutPack, lutcoord.xy).xyz,
		tex2D(SamplerNFSCLutPack, float2(lutcoord.x + texelsize.y, lutcoord.y)).xyz,
		lerpfact
	);

	float lenOrig = max(length(color.xyz), 0.0001);
	float lenLut  = max(length(lutcolor.xyz), 0.0001);
	color.xyz = lerp(color.xyz / lenOrig, lutcolor.xyz / lenLut, fNFSC_LutChroma) * lerp(lenOrig, lenLut, fNFSC_LutLuma);

	res = float4(saturate(color.xyz), 1.0);
}

technique NFSC_LUT_Pack
{
	pass LUT_Apply
	{
		VertexShader = PostProcessVS;
		PixelShader = PS_NFSC_LUT_Pack;
	}
}
